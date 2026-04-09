FROM node:18

WORKDIR /app


# install system dependencies
RUN apt-get update && \
    apt-get install -y python3 python3-full python3-pip nginx gettext-base


# copy project files
COPY . .


# install frontend dependencies and build React
RUN cd frontend && npm install && npm run build


# install backend dependencies
RUN cd backend && npm install


# install python dependencies
RUN pip3 install --break-system-packages flask requests


# nginx config template
COPY nginx/nginx.conf /etc/nginx/nginx.conf.template


# Render will provide PORT automatically
EXPOSE 3000


# start all services
CMD envsubst '$PORT' < /etc/nginx/nginx.conf.template > /etc/nginx/nginx.conf && \
    nginx && \
    python3 waf/app.py & \
    node backend/server.js
