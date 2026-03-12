export interface Paths {
  "/healthz": {
    get: {
      responses: {
        200: { status: "ok" };
      };
    };
  };
}
