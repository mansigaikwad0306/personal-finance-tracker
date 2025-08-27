FROM grafana/grafana:latest

COPY dashboards/finance-dashboard.json /var/lib/grafana/dashboards/finance-dashboard.json

ENV GF_SECURITY_ADMIN_PASSWORD=your_secure_password
ENV GF_AUTH_ANONYMOUS_ENABLED=true
ENV GF_AUTH_ANONYMOUS_ORG_ROLE=Viewer

EXPOSE 3000

USER grafana

CMD ["/run.sh"]