FROM node:18

WORKDIR /app

# install python + nginx
RUN apt-get update && \
    apt-get install -y python3 python3-venv python3-pip nginx gettext-base

# copy project
COPY . .

# build react
RUN cd frontend && npm install && npm run build

# install backend deps
RUN cd backend && npm install

# create python virtual env
RUN python3 -m venv /opt/venv

# activate venv + install packages
RUN /opt/venv/bin/pip install -r requirements.txt

# copy nginx config template
COPY nginx/nginx.conf /etc/nginx/nginx.conf.template

# make venv python default
ENV PATH="/opt/venv/bin:$PATH"

EXPOSE 10000

CMD envsubst '$PORT' < /etc/nginx/nginx.conf.template > /etc/nginx/nginx.conf && \
    nginx && \
    python waf/app.py & \
    node backend/server.js
