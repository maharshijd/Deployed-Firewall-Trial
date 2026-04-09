FROM node:18

WORKDIR /app

RUN apt-get update && \
    apt-get install -y python3 python3-full python3-pip nginx gettext-base

COPY . .

RUN cd frontend && npm install && npm run build

RUN cd backend && npm install

RUN pip3 install --break-system-packages flask requests

COPY nginx/nginx.conf /etc/nginx/nginx.conf.template

EXPOSE 3000

CMD python3 waf/app.py & \
    node backend/server.js & \
    sleep 5 && \
    envsubst '$PORT' < /etc/nginx/nginx.conf.template > /etc/nginx/nginx.conf && \
    nginx -g 'daemon off;'
