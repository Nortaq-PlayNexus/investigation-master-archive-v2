# Course Notes: Building REST APIs with Python and Flask

Source: user-provided Coursera learning material (sample).

## REST API fundamentals

A REST API exposes resources over HTTP using standard verbs. The most common
mapping is: GET to read a resource, POST to create, PUT or PATCH to update,
and DELETE to remove. Each resource has a stable URL, and responses are
typically JSON with an appropriate HTTP status code (200 for success, 201 for
creation, 400 for client errors, 404 when a resource is missing, 500 for
server errors).

## Application structure

A simple Flask application separates concerns: the application factory creates
the app instance, blueprints group related routes, and models describe the
data. A typical layout is:

```text
app/
  __init__.py      # application factory
  routes.py        # endpoint definitions
  models.py        # data models
  config.py        # configuration
run.py             # entry point
tests/
  test_api.py      # API tests
```

## Implementing an endpoint

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

items = {}

@app.get("/items")
def list_items():
    return jsonify(list(items.values())), 200

@app.post("/items")
def create_item():
    data = request.get_json()
    item_id = str(len(items) + 1)
    items[item_id] = data
    return jsonify(items[item_id]), 201

@app.get("/items/<item_id>")
def get_item(item_id):
    item = items.get(item_id)
    if item is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(item), 200
```

## Testing REST APIs

Test the API through the Flask test client: it simulates HTTP requests without
running a real server. Use fixtures to reset state between tests, assert on
status codes and JSON bodies, and cover success and error paths (missing
resource, bad input).

```python
import pytest
from app import create_app

@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_create_and_get_item(client):
    resp = client.post("/items", json={"name": "widget"})
    assert resp.status_code == 201
    resp = client.get("/items/1")
    assert resp.status_code == 200
```

## Key takeaways

- Map HTTP verbs to resource operations consistently.
- Return correct status codes and consistent JSON shapes.
- Keep the application factory pattern so configuration and testing stay clean.
- Always test both the success path and the error path.
