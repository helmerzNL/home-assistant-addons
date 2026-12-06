# Home Assistant app, beta: the `beta` image of the app, which moves with every build of its beta branch. The Supervisor builds this on the
# device and pulls the base image again for every update; `version` in config.yaml is only the marker of the build.
ARG BUILD_VERSION=1.0.0
FROM ghcr.io/helmerznl/hitradar:beta

USER root
COPY run.py /run.py
ENTRYPOINT []
CMD ["python", "/run.py"]
