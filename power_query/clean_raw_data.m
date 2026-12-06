let
    // Set the workbook path in Power BI's data source dialog.
    Source = Excel.Workbook(
        File.Contents("C:\YOUR_PATH\IT_Expenditure_Practice.xlsx"),
        null,
        true
    ),
    RawData = Source{[Item="Raw_Data", Kind="Sheet"]}[Data],
    PromotedHeaders = Table.PromoteHeaders(RawData, [PromoteAllScalars=true]),
    TypedColumns = Table.TransformColumnTypes(
        PromotedHeaders,
        {
            {"RecordID", Int64.Type},
            {"MonthStart", type date},
            {"FiscalYear", Int64.Type},
            {"Region", type text},
            {"BusinessArea", type text},
            {"ITArea", type text},
            {"CostElementGroup", type text},
            {"CostCenter", type text},
            {"PlanAmount", Currency.Type},
            {"ActualAmount", Currency.Type},
            {"ForecastAmount", Currency.Type},
            {"CostDriverMetric", type text},
            {"CostDriverIndex", type number},
            {"CostDriverUnit", type text},
            {"ScenarioNote", type text}
        }
    ),
    TrimmedText = Table.TransformColumns(
        TypedColumns,
        {
            {"Region", each Text.Trim(_), type text},
            {"BusinessArea", each Text.Trim(_), type text},
            {"ITArea", each Text.Trim(_), type text},
            {"CostElementGroup", each Text.Trim(_), type text},
            {"CostCenter", each Text.Trim(_), type text},
            {"CostDriverMetric", each Text.Trim(_), type text}
        }
    ),
    // One row per MonthStart x Region x BusinessArea x ITArea x CostElementGroup.
    Deduplicated = Table.Distinct(
        TrimmedText,
        {"MonthStart", "Region", "BusinessArea", "ITArea", "CostElementGroup"}
    )
in
    Deduplicated
