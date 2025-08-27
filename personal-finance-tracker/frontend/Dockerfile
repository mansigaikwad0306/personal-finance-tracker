FROM nginx:alpine AS build

COPY src /usr/share/nginx/html

FROM nginx:alpine

COPY --from=build /usr/share/nginx/html /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]