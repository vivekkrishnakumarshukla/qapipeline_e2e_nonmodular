import { test } from '@playwright/test';
import { LoginPage } from '../../pages/LoginPage.js';

// Source: SAMPLE-LOGIN-001
test.describe('Login feature', () => {
  test('shows error for invalid login', async ({ page }) => {
    const loginPage = new LoginPage(page);
    await loginPage.goto();
    await loginPage.login('invalid@example.com', 'wrong-password');
    await loginPage.expectLoginError();
  });
});
