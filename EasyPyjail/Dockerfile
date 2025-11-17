FROM python:3.11-slim

ARG UNPRIV_USER=pyjail
ARG UNPRIV_UID=10001
ARG UNPRIV_GID=10001

ENV APP_DIR=/home/${UNPRIV_USER}/app

RUN groupadd -g ${UNPRIV_GID} ${UNPRIV_USER} \
 && useradd -m -u ${UNPRIV_UID} -g ${UNPRIV_GID} -s /usr/sbin/nologin ${UNPRIV_USER} \
 && mkdir -p ${APP_DIR} \
 && chown -R ${UNPRIV_USER}:${UNPRIV_USER} /home/${UNPRIV_USER}

WORKDIR ${APP_DIR}

COPY --chown=${UNPRIV_USER}:${UNPRIV_USER} Akinator.py ${APP_DIR}/Akinator.py
COPY --chown=${UNPRIV_USER}:${UNPRIV_USER} flag.txt /flag.txt

# Run as non-root user
USER ${UNPRIV_USER}

ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python", "-u", "Akinator.py"]

