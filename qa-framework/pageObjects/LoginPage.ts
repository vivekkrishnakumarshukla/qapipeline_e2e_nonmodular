import { Page, Locator } from '@playwright/test';

export class LoginPageObjects {
  constructor(private readonly page: Page) {}

  usernameInput(): Locator {
    return this.page.getByTestId('email');
  }

  passwordInput(): Locator {
    return this.page.getByTestId('password');
  }

  loginButton(): Locator {
    return this.page.getByRole('button', { name: /log in|login|sign in/i });
  }

  errorMessage(): Locator {
    return this.page.getByRole('alert');
  }
}
