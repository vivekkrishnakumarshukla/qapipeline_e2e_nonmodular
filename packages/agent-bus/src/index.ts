import Redis from 'ioredis';
import { z } from 'zod';

export const AgentMessageSchema = z.object({
  id: z.string(),
  schema_version: z.string(),
  event_name: z.string(),
  phase: z.string(),
  agent_id: z.string(),
  type: z.enum(['trigger', 'data', 'done', 'error', 'health']),
  timestamp: z.string(),
  correlation_id: z.string(),
  payload: z.record(z.any())
});

export type AgentMessage = z.infer<typeof AgentMessageSchema>;

export class AgentBus {
  private redis: Redis;
  constructor(redisUrl = process.env.REDIS_URL ?? 'redis://localhost:6379') {
    this.redis = new Redis(redisUrl);
  }
  async publish(stream: string, message: AgentMessage) {
    AgentMessageSchema.parse(message);
    return this.redis.xadd(stream, '*', 'message', JSON.stringify(message));
  }
}
