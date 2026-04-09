import requests

from flask import Flask, request, Response

from detector import detect_attack


app = Flask(__name__)

BACKEND_URL = "http://localhost:5001"


@app.route("/", defaults={"path": ""}, methods=["GET","POST","PUT","DELETE"])
@app.route("/<path:path>", methods=["GET","POST","PUT","DELETE"])
def waf_proxy(path):

    data = request.get_data(as_text=True)

    attack = detect_attack(data)

    if attack:

        return "Blocked by WAF", 403


    url = f"{BACKEND_URL}/{path}"


    resp = requests.request(

        method=request.method,
        url=url,
        headers=request.headers,
        data=request.get_data(),
        cookies=request.cookies,
        allow_redirects=False

    )


    return Response(

        resp.content,
        resp.status_code,
        resp.headers.items()

    )


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
