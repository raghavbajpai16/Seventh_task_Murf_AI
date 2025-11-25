export interface AppConfig {
  pageTitle: string;
  pageDescription: string;
  companyName: string;

  supportsChatInput: boolean;
  supportsVideoInput: boolean;
  supportsScreenShare: boolean;
  isPreConnectBufferEnabled: boolean;

  logo: string;
  startButtonText: string;
  accent?: string;
  logoDark?: string;
  accentDark?: string;

  // for LiveKit Cloud Sandbox
  sandboxId?: string;
  agentName?: string;
}

export const APP_CONFIG_DEFAULTS: AppConfig = {
  companyName: 'Zerodha',
  pageTitle: 'Zerodha SDR Agent',
  pageDescription: 'Talk to Priya, your personal Sales Development Representative',

  supportsChatInput: true,
  supportsVideoInput: false,
  supportsScreenShare: false,
  isPreConnectBufferEnabled: true,

  logo: '/lk-logo.svg',
  accent: '#387ed1', // Zerodha Blue
  logoDark: '/lk-logo-dark.svg',
  accentDark: '#387ed1', // Zerodha Blue
  startButtonText: 'Connect with Priya',

  // for LiveKit Cloud Sandbox
  sandboxId: undefined,
  agentName: undefined,
};
