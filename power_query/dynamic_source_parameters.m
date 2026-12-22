// Dynamic Source Folder Parameter (avoids hardcoded paths breaking refresh)
// Define pSourceFolder as a Text Parameter in Power BI / Excel Power Query:
//   pSourceFolder = "C:\Path\To\sample_data"

let
    Source = Csv.Document(
        File.Contents(pSourceFolder & "\Sales.csv"),
        [Delimiter=",", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Transaction_ID", type text},
        {"Sales_Date", type date},
        {"Store", type text},
        {"SKU", type text},
        {"Quantity", Int64.Type},
        {"Unit_Price", type number},
        {"Gross_Sales", type number},
        {"Discount_Amount", type number},
        {"Net_Sales", type number}
    })
in
    ChangedTypes
