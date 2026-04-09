FROM node:18

WORKDIR /app

# install python
RUN apt-get update && apt-get install -y python3 python3-pip nginx

# copy project
COPY . .

# install frontend deps
RUN cd frontend && npm install && npm run build

# install backend deps
RUN cd backend && npm install

# install python deps
RUN pip3 install -r requirements.txt

# copy nginx config
RUN rm /etc/nginx/sites-enabled/default
COPY nginx/nginx.conf /etc/nginx/nginx.conf

EXPOSE 10000

CMD service nginx start && \
    python3 waf/app.py & \
    node backend/server.js
