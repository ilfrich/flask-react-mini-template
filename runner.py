from flask import Flask

import api.static_api as static_api

if __name__ == "__main__":
    print("==========================================")
    print("           Starting application")
    print("==========================================")

    # create flask app
    app = Flask(__name__)
    # register endpoints for frontend (index.html, index.js, styles.css) - compiled by webpack into ./static/
    static_api.register_endpoints(app, is_dev=True)
    # register your application endpoints below

    # start flask app
    app.run(host='0.0.0.0', port=5555, debug=True)  # debug=True prevents caching of templates/index.html
