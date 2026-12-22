FROM ubuntu:22.04
RUN apt-get update && apt-get install -y --no-install-recommends fortune-mod cowsay netcat-openbsd bash && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY wisecow.sh /app/wisecow.sh
RUN chmod +x /app/wisecow.sh && useradd -m wisecow && chown -R wisecow:wisecow /app
USER wisecow
EXPOSE 4499
CMD ["/app/wisecow.sh"]
