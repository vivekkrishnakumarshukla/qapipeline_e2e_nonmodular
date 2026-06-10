import { Page } from '@playwright/test';

export abstract class BasePage {
  constructor(protected readonly page: Page) {}
  abstract goto(): Promise<void>;

  async waitForAppReady(): Promise<void> {
    await this.page.waitForLoadState('domcontentloaded');
  }
}
