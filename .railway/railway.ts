// Hạ tầng Railway. Push git KHÔNG áp dụng file này; phải chạy `railway config apply`.
// Resource đang có trên Railway mà thiếu ở đây sẽ bị xoá khi apply: luôn xem plan trước.
import { defineRailway, github, postgres, preserve, project, service } from "railway/iac";

export default defineRailway(() => {
  const db = postgres("postgres");

  const source = github("FPT-IS-SuperApp/superapp-backend", { branch: "main" });
  const build = { builder: "DOCKERFILE", dockerfilePath: "Dockerfile" } as const;
  const env = { DATABASE_URL: db.env.DATABASE_URL };

  // Không khai báo start: dùng CMD trong Dockerfile.
  const api = service("api", {
    source,
    build,
    // Các biến Keycloak đặt trong dashboard Railway, file này chỉ giữ nguyên giá trị.
    env: {
      ...env,
      KEYCLOAK_ISSUER: preserve(),
      KEYCLOAK_INTERNAL_URL: preserve(),
      KEYCLOAK_CLIENT_ID: preserve(),
      KEYCLOAK_CLIENT_SECRET: preserve(),
      KEYCLOAK_REDIRECT_URI: preserve(),
    },
    preDeploy: "alembic upgrade head",
    healthcheck: "/health/ready",
  });

  const worker = service("worker", {
    source,
    build,
    env,
    start: "python -m app.worker.main",
  });

  return project("superapp-backend", { resources: [db, api, worker] });
});
