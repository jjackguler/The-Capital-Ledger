# The Capital Ledger

A local newspaper for Ottawa. This is the design prototype: a front page, live traffic with a spoken bulletin, and sample stories.

To see it, open `index.html` in a browser. There is nothing to install.

- `index.html`: all pages and text
- `style.css`: layout, colour and type
- `live.js`: live roads, weather, map, cameras and Ledger Radio
- `snapshot.js`: saved data, shown only when the live feeds cannot be reached
- `images/`: 3D illustrations made for this paper

## Live data

- Roads and cameras: City of Ottawa, https://traffic.ottawa.ca/en/opendata, no key needed. The city asks developers who use camera images to register.
- Weather: Environment and Climate Change Canada, https://api.weather.gc.ca
- The bulletin is read by the voice built into the visitor's browser, so it costs nothing to run.

The headlines Ledger Radio reads are in `NEWS` in `live.js`. Each has an end date and drops out on its own.

The stories are samples drafted with AI from the public reports linked under each one. No editor has reviewed them.
