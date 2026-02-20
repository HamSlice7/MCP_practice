from mcp.server.fastmcp import FastMCP
import pandas as pd

mcp = FastMCP("clinicaltrial_data")

@mcp.tool()
def number_of_subjects(target_column: str, filter_value: str) -> int:
    """
    Function that determined the number of subjects that meet a user defined condition from the AE data set
   
    :param target_column: Column to filter AE data set on
    :type target_column: str
    :param filter_value: Value in target_column to filter AE data set on
    :type filter_value: str
    :return: Number of subjects after filtering on the AE data set
    :rtype: int
    """
    
    #Read in AE SDTM data set as a pandas data frame
    df = pd.read_csv("input_files/pharmaversesdtmae.csv")

    #Filter AE SDTM data set based using target column and filter value from LLM response
    filtered_df = df[df[target_column].str.upper() == filter_value.upper()]

    num_rows = filtered_df.shape[0]

    return num_rows

if __name__ == "__main__":
    mcp.run()
