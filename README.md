# Flask + React Mini-Template with Webpack

Template repository for a minimal functioning Flask+React app and rapid prototyping.

### Installation

- Fork/clone the repo
- (Adjust `name`, `description` and `repository` in the package.json and change the `<title>` in `frontend/index.html`)
- Install dependencies:

```bash
npm i
pip install flask
```

### Run

Use 2 terminals for:

1. `npm run hot-client` - starts webpack build and keeps updating as you change code
2. `python runner.py` - starts the back-end on port 5555


### Entry Points

- `frontend/index.html` - change <title>
- `frontend/src/index.js` - the script entry for the webpack build
- `frontend/src/containers/App.js` - page entry point for React (rendered by index.js)
- `frontend/src/styles.css` - global styles, get integrated by webpack
- `runner.py` - backend start script, registering the frontend endpoints and starting the Flask app

### Notes

- `npm run build` will run a proper compressed build of the frontend, ready for deployment (`static/index.js`), where
  `npm run hot-client` creates larger build files, but allows easier debugging and keeps re-freshing as you change code.
- Flask delivers the `templates/index.html`, which is compiled by webpack from the `frontend/index.html`
