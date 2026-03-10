module.exports = {
  apps: [
    {
      name: 'ui-k',
      script: 'server.js',
      cwd: '/Users/aitraining2u/UI_K',
      interpreter: '/Users/aitraining2u/.local/bin/node',
      env: {
        PORT: 8080,
        UI_K_PASSWORD: process.env.UI_K_PASSWORD || 'changeme',
      },
      restart_delay: 2000,
      max_restarts: 50,
    },
    {
      name: 'ui-k-tunnel',
      script: '/Users/aitraining2u/.local/bin/cloudflared',
      args: 'tunnel run',
      restart_delay: 5000,
      max_restarts: 20,
    },
  ],
};
