const path = require('path');
const PROJECT_ROOT = path.resolve(__dirname);

module.exports = {
  apps: [
    {
      name: 'ui-k-tunnel',
      script: 'cloudflared',
      args: 'tunnel run',
      restart_delay: 5000,
      max_restarts: 20,
    },
  ],
};
