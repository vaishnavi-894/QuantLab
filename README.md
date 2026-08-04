# QuantLab
An AI-powered quantitative research platform for financial machine learning, strategy backtesting, and paper trading.

## Project Architecture


                    QuantLab

                        │
        ┌───────────────┴───────────────┐
        │                               │
        ▼                               ▼
  Configuration                    Logging
(config/settings.yaml)         (logs/application.log)
        │                               │
        ▼                               ▼
load_config()                  setup_logger()
                \             /
                 \           /
                  ▼         ▼
                download.py (main)
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
download_stock_data() validate_market_data() save_raw_data()
                                        │
                                        ▼
                              generate_metadata()
                                        │
                                        ▼
                             data/raw/*.csv
                             metadata.json
