FROM oven/bun:1
WORKDIR /app
COPY . /app
RUN base64 -d /app/usdt_monitor_pro.source.gz.b64 | gzip -dc > /app/usdt_monitor_pro.ts
ENV RAILWAY_VOLUME_MOUNT_PATH=/data
CMD ["bun", "run", "/app/usdt_monitor_pro.ts"]
