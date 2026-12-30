FROM alpine:3.22@sha256:49340b346798875b5592e5d420241f2f9cfba5f47e62ebb1446a1b34734e898f AS ca
FROM ubuntu:24.04@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09
COPY --from=ca /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
RUN sed -i "s@http://ports.ubuntu.com/ubuntu-ports/@https://snapshot.ubuntu.com/ubuntu/20261215T000000Z/@g" /etc/apt/sources.list.d/ubuntu.sources && apt-get update --error-on=any && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      build-essential clang cmake git curl ca-certificates openssl python3 pkg-config \
      libboost-dev libboost-thread-dev libboost-filesystem-dev libboost-iostreams-dev \
      libgmp-dev libsodium-dev libssl-dev unzip zip libdigest-sha-perl util-linux
WORKDIR /checks
COPY smoke.mpc verify.sh ./
CMD ["bash","verify.sh"]
