from demo_server import create_app

app, register_server = create_app(4)

if __name__ == "__main__":
    register_server()
    app.run(host="127.0.0.1", port=5004)
