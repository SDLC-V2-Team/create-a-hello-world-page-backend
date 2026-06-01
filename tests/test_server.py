import pytest
import threading
import tempfile
import os
import socket
import urllib.request
import urllib.error
import shutil
import time
import socketserver

import server

def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]

def wait_for_server(port, timeout=5):
    url = f"http://localhost:{port}/"
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            urllib.request.urlopen(url, timeout=1)
            return
        except (urllib.error.URLError, ConnectionRefusedError, OSError):
            time.sleep(0.1)
    raise TimeoutError("Server did not start in time")

@pytest.fixture(scope='function')
def temp_webroot():
    tmpdir = tempfile.mkdtemp()
    yield tmpdir
    shutil.rmtree(tmpdir)

@pytest.fixture(scope='function')
def test_server(temp_webroot):
    original_dir = server.DIRECTORY
    server.DIRECTORY = temp_webroot
    
    port = get_free_port()
    httpd = socketserver.TCPServer(("", port), server.Handler)
    
    thread = threading.Thread(target=httpd.serve_forever)
    thread.daemon = True
    thread.start()
    
    wait_for_server(port)
    
    yield port
    
    httpd.shutdown()
    httpd.server_close()
    thread.join(timeout=5)
    server.DIRECTORY = original_dir

def test_serve_hello_world(test_server, temp_webroot):
    with open(os.path.join(temp_webroot, "index.html"), "w") as f:
        f.write("<html><body>Hello World</body></html>")
    
    url = f"http://localhost:{test_server}/"
    with urllib.request.urlopen(url) as response:
        assert response.status == 200
        content = response.read().decode()
        assert "Hello World" in content

def test_404_not_found(test_server):
    url = f"http://localhost:{test_server}/nonexistent.html"
    with pytest.raises(urllib.error.HTTPError) as excinfo:
        urllib.request.urlopen(url)
    assert excinfo.value.code == 404

def test_directory_listing(test_server, temp_webroot):
    url = f"http://localhost:{test_server}/"
    with urllib.request.urlopen(url) as response:
        assert response.status == 200
        content = response.read().decode()
        assert "Directory listing" in content or "Index of" in content