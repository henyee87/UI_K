const path = require('path');
const PROJECT_ROOT = path.resolve(__dirname);

module.exports = {
  apps: [
    {
      name: 'ui-k',
      script: 'server.js',
      cwd: path.join(PROJECT_ROOT, 'UI_K'),
      env: {
        PORT: 8080,
        UI_K_PASSWORD: process.env.UI_K_PASSWORD || 'changeme',
        WORKSPACE_DIR: PROJECT_ROOT,
      },
      restart_delay: 2000,
      max_restarts: 50,
    },
    {
      name: 'ui-k-tunnel',
      script: 'cloudflared',
      args: 'tunnel run',
      restart_delay: 5000,
      max_restarts: 20,
    },
  ],
};
