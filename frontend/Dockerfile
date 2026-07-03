# ---- Builder: build the SPA ----
FROM node:20-alpine AS builder

WORKDIR /app

# Copy just package files for better layer caching
COPY package.json package-lock.json* ./
RUN npm ci

# Copy the rest of the source
COPY . .

# Build for production. Empty API base means the SPA calls relative URLs,
# which nginx below proxies to the backend service.
ENV VITE_API_BASE_URL=""
RUN npm run build

# ---- Runtime: nginx serving the static build ----
FROM nginx:1.27-alpine

# Custom nginx config with SPA fallback + /api proxy
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy built static assets from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
