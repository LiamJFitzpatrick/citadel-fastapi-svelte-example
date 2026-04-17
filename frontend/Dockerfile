FROM docker.io/library/node:20-alpine AS build

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . ./

RUN npm run build

FROM docker.io/library/nginx:1.25-alpine

ENV BACKEND_URL=http://host.containers.internal:8000/
COPY nginx.conf /etc/nginx/templates/default.conf.template
COPY --from=build /app/build /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
