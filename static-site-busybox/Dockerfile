FROM busybox:1.37
RUN adduser -D static
WORKDIR /home/static

COPY start.sh /usr/local/bin/start.sh
RUN chmod +x /usr/local/bin/start.sh

COPY index.html haloy-curlew.svg ./
RUN chown -R static:static /home/static

USER static

CMD ["/usr/local/bin/start.sh"]
