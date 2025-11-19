from flask import Flask, render_template_string, request

app = Flask(__name__)

# Auto-escaped: {{ }} will escape special HTML chars
TEMPLATE = """
<!doctype html>
<html>
  <head><title>Welcome</title></head>
  <body>
    <h1>Hello, {{ username }}</h1>
    <p>Your message:</p>
    <div>{{ message }}</div>
  </body>
</html>
"""

@app.route("/show")
def show():
    username = request.args.get("username", "")
    message = request.args.get("message", "")
    # Rendering with default auto-escaping prevents script execution
    return render_template_string(TEMPLATE, username=username, message=message)

if __name__ == "__main__":
    app.run(debug=True)
