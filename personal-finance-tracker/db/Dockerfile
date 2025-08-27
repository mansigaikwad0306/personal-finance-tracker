FROM mysql:5.7

ENV MYSQL_ROOT_PASSWORD=root_password
ENV MYSQL_DATABASE=finance_tracker
ENV MYSQL_USER=user
ENV MYSQL_PASSWORD=user_password

COPY init.sql /docker-entrypoint-initdb.d/