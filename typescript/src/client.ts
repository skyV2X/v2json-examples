export const BASE_URL = "https://v2json.skyv2x.com/api/v1";
const DEFAULT_RETRY_AFTER = 10;

export type Json = Record<string, any>;

export const stationIdKey = (header: Json): string =>
  ["stationID", "stationId"].find((k) => k in header)!;

export class V2JsonError extends Error {
  status: number;
  detail: string;

  constructor(status: number, detail: string) {
    super(`${status}: ${detail}`);
    this.status = status;
    this.detail = detail;
  }
}

export class Client {
  private baseUrl: string;
  private maxRetries: number;

  constructor(baseUrl = BASE_URL, maxRetries = 3) {
    this.baseUrl = baseUrl;
    this.maxRetries = maxRetries;
  }

  private async request(method: string, path: string, body?: Json): Promise<Json> {
    for (let attempt = 0; ; attempt++) {
      const res = await fetch(`${this.baseUrl}${path}`, {
        method,
        headers: body ? { "Content-Type": "application/json" } : undefined,
        body: body ? JSON.stringify(body) : undefined,
      });
      if (res.status === 429 && attempt < this.maxRetries) {
        const wait = Number(res.headers.get("Retry-After") ?? DEFAULT_RETRY_AFTER);
        await new Promise((resolve) => setTimeout(resolve, wait * 1000));
        continue;
      }
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new V2JsonError(res.status, String(data.detail ?? data.message ?? res.statusText));
      return data;
    }
  }

  async types(): Promise<Json[]> {
    return (await this.request("GET", "/types")).types;
  }

  sample(typeId: string): Promise<Json> {
    return this.request("GET", `/samples/${typeId}`);
  }

  decode(hex: string, type = "auto", enrich = true): Promise<Json> {
    return this.request("POST", "/decode", { hex, type, enrich });
  }

  encode(payload: Json, type: string): Promise<Json> {
    return this.request("POST", "/encode", { payload, type });
  }

  verify(hex: string): Promise<Json> {
    return this.request("POST", "/verify", { hex });
  }
}
