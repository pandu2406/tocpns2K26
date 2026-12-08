FROM node:22-alpine

WORKDIR /app

COPY package.json server.mjs smart_search.mjs ./
COPY lib ./lib
COPY public ./public
COPY data ./data

RUN chown -R node:node /app

USER node

ENV NODE_ENV=production
ENV PORT=7860
ENV HOST=0.0.0.0
ENV BASE_PATH=/tryoutcpns2026

EXPOSE 7860

CMD ["node", "server.mjs"]
