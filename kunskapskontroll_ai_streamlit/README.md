# Kunskapskontroll AI Streamlit Application

This project is a Streamlit application designed to analyze diamond data and visualize the results. It is based on the analysis performed in the Jupyter notebook and aims to provide an interactive interface for users to explore the data.

## Project Structure

```
kunskapskontroll_ai_streamlit
├── src
│   └── app.py          # Main entry point for the Streamlit application
├── requirements.txt     # Lists the dependencies required for the project
└── README.md            # Documentation for the project
```

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd kunskapskontroll_ai_streamlit
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

To run the Streamlit application, execute the following command:

```
streamlit run src/app.py
```

This will start the Streamlit server and open the application in your default web browser.

## Features

- Interactive visualizations of diamond data.
- Analysis of price, carat, cut, color, and clarity.
- Insights into the relationships between different attributes of diamonds.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.