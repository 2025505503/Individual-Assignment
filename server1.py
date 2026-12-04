
import socket

HOST = "127.0.0.1"
PORT = 8687

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(5)

print(f"HTTP Server running at http://{HOST}:{PORT}")

while True:
    client, address = server.accept()
    print("Client connected:", address)

    with client:
        request = client.recv(4096).decode("utf-8")
        print("\nRequest received:")
        print(request)

        # Read the request line
        request_line = request.split("\r\n")[0]
        parts = request_line.split()

        if len(parts) < 3:
            status = "400 Bad Request"
            body = "Invalid HTTP request"

        else:
            method = parts[0]
            path = parts[1]

            if method != "GET":
                status = "405 Method Not Allowed"
                body = "Only GET is supported"

            elif path == "/":
                status = "200 OK"
                body = """
                <html>
                    <body>
                        <h2>Welcome to Individual Assignment.</h2>
                        <p>This is my network socket programming project.</p>
                        <p>This is the demo for HTTP.</p>
                    </body>
                </html>
                """

            else:
                status = "404 Not Found"
                body = "Page not found"

        response = (
            f"HTTP/1.1 {status}\r\n"
            "Content-Type: text/html; charset=utf-8\r\n"
            f"Content-Length: {len(body.encode('utf-8'))}\r\n"
            "Connection: close\r\n"
            "\r\n"
            f"{body}"
        )

        client.sendall(response.encode("utf-8"))

    print("Response sent:", status)
