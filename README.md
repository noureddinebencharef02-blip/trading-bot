# Python trading bot starter

A local backtest that simulates buy and sell orders from a daily CSV. It uses
a 3-day versus 5-day moving average, starts with 1,000 units of cash, and holds
at most one share. Signals use closing prices and orders execute at the next
available open. The example uses synthetic data and assumes zero fees and
slippage. It has no broker connection or external dependencies.

| Path | Purpose |
| --- | --- |
| trading_bot/__main__.py | Command-line entry point and simulation |
| data/sample_prices.csv | Synthetic daily prices |
| .gitignore | Excludes local environments, secrets, and Python cache |
| README.md | Run and publishing instructions |

## Run locally

Unzip the archive, open a terminal in the extracted `trading-bot` folder, and run:

```bash
python3 -m trading_bot data/sample_prices.csv
```

The sample buys at 108, sells at 101, and ends with equity of 993.00.

## Publish to GitHub

1. Install Git and the GitHub CLI (`gh`). Run the following in the extracted
   `trading-bot` folder to initialize Git and review the files staged for publication.

   ```bash
   git init -b main
   git add .gitignore README.md trading_bot data
   git diff --cached --stat
   git commit -m "Add Python trading bot starter"
   ```

   If Git requests your identity, run `git config user.name "Your Name"` and
   `git config user.email "YOUR_GITHUB_COMMIT_EMAIL"`, then retry the commit.
   Use your GitHub no-reply address if you want to keep your email private.

2. Authenticate with GitHub in the browser. Confirm the account before publishing.

   ```bash
   gh auth login --hostname github.com --git-protocol https --web
   gh auth status --hostname github.com
   ```

3. Create a new public repository and push the initial commit. Choose another
   repository name if you already use `trading-bot`.

   ```bash
   gh repo create trading-bot --public --source=. --remote=origin --push
   gh repo view --web
   ```

   If you already created an empty repository on GitHub, use its clone URL instead
   of running the create command. Replace YOUR_USERNAME with your GitHub username.

   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/trading-bot.git
   git push -u origin main
   ```

4. Verify that GitHub shows the README, source code, and CSV on the `main` branch.
