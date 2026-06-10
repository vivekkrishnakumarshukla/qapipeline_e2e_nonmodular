import { z } from 'zod';

export const TestScenarioSchema = z.object({
  id: z.string(),
  source_id: z.string(),
  title: z.string(),
  description: z.string(),
  gherkin: z.string(),
  tags: z.array(z.string()),
  priority: z.enum(['P0', 'P1', 'P2', 'P3'])
});

export const FailureClassificationSchema = z.object({
  execution_result_id: z.string(),
  category: z.enum(['app_bug','test_flaky','env_issue','data_issue','selector_issue','assertion_issue']),
  confidence: z.enum(['high','medium','low']),
  explanation: z.string(),
  auto_healable: z.boolean(),
  retry_recommended: z.boolean()
});
