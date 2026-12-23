# Kata: Leave the Tools at Home. Stage "make" runs make.py. The last stage serves the page.
FROM python:3.14-slim AS make
WORKDIR /make
COPY make.py products.csv ./
RUN python make.py

FROM nginx:1.30-alpine
COPY --from=make /make/index.html /usr/share/nginx/html/index.html
