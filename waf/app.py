import requests

from flask import Flask, request, Response

from detector import detect_attack


app = Flask(__name__)


BACKEND_URL = "http://127.0.0.1:5001"


@app.route("/", defaults={"path": ""}, methods=["GET","POST","PUT","DELETE","PATCH"])
@app.route("/<path:path>", methods=["GET","POST","PUT","DELETE","PATCH"])
def waf_proxy(path):

    full_path = "/" + path


    # read request data safely
    body = request.get_data(as_text=True)


    # run firewall detection
    if detect_attack(body):

        return "Blocked by WAF", 403


    # forward request to backend
    url = BACKEND_URL + full_path


    resp = requests.request(

        method=request.method,

        url=url,

        headers={key:value for key,value in request.headers if key != 'Host'},

        data=request.get_data(),

        cookies=request.cookies,

        allow_redirects=False

    )


    excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']


    headers = [

        (name, value)

        for (name, value) in resp.raw.headers.items()

        if name.lower() not in excluded_headers

    ]


    return Response(resp.content, resp.status_code, headers)


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
