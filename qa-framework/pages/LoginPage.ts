import { expect, Page } from '@playwright/test';
import { BasePage } from './BasePage.js';
import { LoginPageObjects } from '../pageObjects/LoginPage.js';

export class LoginPage extends BasePage {
  private readonly objects: LoginPageObjects;

  constructor(page: Page) {
    super(page);
    this.objects = new LoginPageObjects(page);
  }

  async goto(): Promise<void> {
    await this.page.goto('/login');
    await this.waitForAppReady();
  }

  async login(username: string, password: string): Promise<void> {
    await this.objects.usernameInput().fill(username);
    await this.objects.passwordInput().fill(password);
    await this.objects.loginButton().click();
  }

  async expectLoginError(): Promise<void> {
    await expect(this.objects.errorMessage()).toBeVisible();
  }
}
