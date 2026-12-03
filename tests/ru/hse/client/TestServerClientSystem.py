import os
import time
import socket
import shutil
import pytest
from subprocess import Popen, PIPE, TimeoutExpired, STDOUT
from pathlib import Path
from uuid import uuid4

from ru.hse.client.Client import Client


def _wait_ready(process, log_path: Path, port: int) -> None:
    marker = f"Server is running on http://localhost:{port}"
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline and process.poll() is None:
        if marker in log_path.read_text(errors="replace"):
            return
        time.sleep(0.1)
    pytest.fail(
        f"Java server did not become ready\n{log_path.read_text(errors='replace')}"
    )


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield server_url
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        work_dir = tmp_path_factory.mktemp("java-server")
        java = shutil.which("java")
        if java is None:
            pytest.fail("Java 17 is required for the system tests")
        with socket.socket() as reservation:
            reservation.bind(("127.0.0.1", 0))
            port = reservation.getsockname()[1]

        log_path = work_dir / "server.log"
        with log_path.open("w") as log:
            process = Popen(
                [java, "-jar", str(server_dir / "HomeTask04Java.jar"), str(port)],
                cwd=work_dir,
                stdin=PIPE,
                stdout=log,
                stderr=STDOUT,
                text=True,
            )
            try:
                _wait_ready(process, log_path, port)
                yield f"http://127.0.0.1:{port}"
            finally:
                if process.poll() is None:
                    try:
                        process.communicate("stop\n", timeout=5)
                    except TimeoutExpired:
                        process.kill()
                        process.communicate()

    def test_client_register_success(self, server_for_tests):
        self.client = Client(server_for_tests, None)
        # arrange
        rand_value = uuid4().hex
        login = f"register_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self, server_for_tests):
        self.client = Client(server_for_tests, None)
        # arrange
        rand_value = uuid4().hex
        login = f"relogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)
