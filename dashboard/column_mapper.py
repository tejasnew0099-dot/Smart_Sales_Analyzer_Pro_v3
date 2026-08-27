"""
column_mapper.py
---------------------------------------------------------
Smart Sales Analyzer Pro v3
Universal Excel / CSV Column Mapping Engine

Purpose:
    Convert different company column headers into the
    standardized columns expected by the dashboard.

Designed for:
    - Retail
    - E-commerce
    - Distribution
    - B2B
    - IT Solutions
    - SaaS
    - Services
    - Wholesale
    - Enterprise sales data
"""

from difflib import SequenceMatcher

import pandas as pd
import streamlit as st


# ============================================================
# STANDARD BUSINESS SCHEMA
# ============================================================

STANDARD_COLUMNS = {
    "Invoice No": "Transaction / Order identifier",
    "Invoice Date": "Sales / Invoice date",
    "Product ID": "Product identifier / SKU",
    "Product": "Product / Service / Solution name",
    "Category": "Product category",
    "Sub-Category": "Product sub-category",
    "Brand": "Brand / Manufacturer",
    "Customer ID": "Customer identifier",
    "Customer Name": "Customer / Client / Account name",
    "Quantity": "Units / Quantity sold",
    "Unit Price": "Selling price per unit",
    "Unit Cost": "Cost per unit",
    "Net Sales": "Revenue / Net sales",
    "Gross Sales": "Gross sales",
    "Discount Amount": "Discount amount",
    "Discount %": "Discount percentage",
    "Profit": "Profit amount",
    "Profit Margin %": "Profit margin percentage",
    "Country": "Country",
    "State": "State / Province",
    "City": "City",
    "Region": "Sales / Geographic region",
    "Postal Code": "Postal / ZIP / PIN code",
    "Salesperson": "Sales representative / Account executive",
    "Sales Manager": "Sales manager",
    "Sales Channel": "Sales channel",
    "Customer Segment": "Customer segment / type",
    "Payment Method": "Payment method",
    "Payment Status": "Payment status",
    "Order Status": "Order / transaction status",
    "Ship Date": "Shipping / dispatch date",
    "Delivery Date": "Delivery date",
    "Ship Mode": "Shipping / delivery method",
    "Shipping Cost": "Freight / shipping cost",
    "Delivery Days": "Delivery / fulfillment days",
    "Currency": "Transaction currency",
    "Exchange Rate": "Currency exchange rate",
}


# ============================================================
# REQUIRED COLUMNS
# ============================================================

# These are the minimum fields needed to make meaningful
# product-level sales analysis possible.

REQUIRED_COLUMNS = [
    "Invoice Date",
    "Product",
    "Quantity",
    "Net Sales",
]


# ============================================================
# COLUMN ALIASES
# ============================================================

COLUMN_ALIASES = {

    # --------------------------------------------------------
    # TRANSACTION / ORDER
    # --------------------------------------------------------

    "Invoice No": [
        "invoice no",
        "invoice number",
        "invoice #",
        "invoice id",
        "invoice",
        "bill no",
        "bill number",
        "bill id",
        "order no",
        "order number",
        "order #",
        "order id",
        "order number",
        "transaction id",
        "transaction no",
        "transaction number",
        "transaction",
        "transaction code",
        "sales order",
        "sales order no",
        "sales order number",
        "document number",
        "document no",
        "reference number",
        "reference no",
    ],

    # --------------------------------------------------------
    # DATES
    # --------------------------------------------------------

    "Invoice Date": [
        "invoice date",
        "invoice dt",
        "invoice_datetime",
        "invoice time",
        "sales date",
        "sale date",
        "order date",
        "purchase date",
        "transaction date",
        "transaction datetime",
        "booking date",
        "billing date",
        "bill date",
        "date",
        "sales day",
        "order day",
        "created date",
        "created at",
        "created_on",
    ],

    "Ship Date": [
        "ship date",
        "shipping date",
        "shipment date",
        "dispatch date",
        "dispatched date",
        "dispatch day",
        "shipped date",
    ],

    "Delivery Date": [
        "delivery date",
        "delivered date",
        "delivery day",
        "delivered on",
        "actual delivery date",
    ],

    # --------------------------------------------------------
    # PRODUCT ID / SKU
    # --------------------------------------------------------

    "Product ID": [
        "product id",
        "product code",
        "product number",
        "product no",
        "sku",
        "sku id",
        "sku code",
        "sku number",
        "item id",
        "item code",
        "item number",
        "item no",
        "material id",
        "material code",
        "material number",
        "part number",
        "part no",
        "model number",
        "model no",
        "catalog number",
        "catalog no",
    ],

    # --------------------------------------------------------
    # PRODUCT
    # --------------------------------------------------------

    "Product": [
        "product",
        "product name",
        "product title",
        "product description",
        "item",
        "item name",
        "item description",
        "item title",
        "sku description",
        "material",
        "material name",
        "service",
        "service name",
        "service description",
        "solution",
        "solution name",
        "solution description",
        "offering",
        "offering name",
        "software",
        "software name",
        "license",
        "license name",
        "subscription",
        "subscription name",
        "plan",
        "plan name",
    ],

    # --------------------------------------------------------
    # CATEGORY
    # --------------------------------------------------------

    "Category": [
        "category",
        "product category",
        "item category",
        "product group",
        "product line",
        "product family",
        "division",
        "business division",
        "department",
        "department name",
        "service category",
        "solution category",
    ],

    "Sub-Category": [
        "sub category",
        "sub-category",
        "subcategory",
        "product subcategory",
        "product sub-category",
        "item subcategory",
        "item sub-category",
        "sub group",
        "subgroup",
        "product segment",
    ],

    # --------------------------------------------------------
    # BRAND / MANUFACTURER
    # --------------------------------------------------------

    "Brand": [
        "brand",
        "brand name",
        "manufacturer",
        "manufacturer name",
        "vendor",
        "vendor name",
        "supplier",
        "supplier name",
        "oem",
        "maker",
        "maker name",
    ],

    # --------------------------------------------------------
    # CUSTOMER
    # --------------------------------------------------------

    "Customer ID": [
        "customer id",
        "customer code",
        "customer number",
        "customer no",
        "client id",
        "client code",
        "client number",
        "account id",
        "account code",
        "account number",
        "account no",
        "buyer id",
        "buyer number",
        "customer reference",
    ],

    "Customer Name": [
        "customer",
        "customer name",
        "client",
        "client name",
        "account",
        "account name",
        "company",
        "company name",
        "customer company",
        "client company",
        "buyer",
        "buyer name",
        "organization",
        "organisation",
        "organization name",
        "organisation name",
        "customer account",
        "account holder",
    ],

    # --------------------------------------------------------
    # QUANTITY
    # --------------------------------------------------------

    "Quantity": [
        "quantity",
        "qty",
        "qty sold",
        "quantity sold",
        "units",
        "units sold",
        "unit sold",
        "units purchased",
        "quantity purchased",
        "order quantity",
        "sales quantity",
        "sales qty",
        "volume",
        "number of units",
        "item quantity",
    ],

    # --------------------------------------------------------
    # PRICING
    # --------------------------------------------------------

    "Unit Price": [
        "unit price",
        "selling price",
        "sale price",
        "sales price",
        "price",
        "unit selling price",
        "retail price",
        "list price",
        "selling rate",
        "sales rate",
        "rate per unit",
        "price per unit",
    ],

    "Unit Cost": [
        "unit cost",
        "cost per unit",
        "purchase price",
        "buying price",
        "cost price",
        "purchase cost",
        "cogs per unit",
        "cost/unit",
        "unit purchase cost",
    ],

    # --------------------------------------------------------
    # SALES / REVENUE
    # --------------------------------------------------------

    "Net Sales": [
        "net sales",
        "net revenue",
        "revenue",
        "sales",
        "sales revenue",
        "total sales",
        "sales amount",
        "sales value",
        "sales amount net",
        "net amount",
        "net sales amount",
        "net sales value",
        "revenue amount",
        "revenue value",
        "total revenue",
        "total revenue amount",
        "gross revenue",
        "billing amount",
        "billing value",
        "invoice amount",
        "invoice value",
        "line amount",
        "extended amount",
        "extended price",
        "total price",
        "transaction amount",
        "transaction value",
        "order amount",
        "order value",
    ],

    "Gross Sales": [
        "gross sales",
        "gross sales amount",
        "gross sales value",
        "gross revenue",
        "gross amount",
        "gross value",
    ],

    # --------------------------------------------------------
    # DISCOUNT
    # --------------------------------------------------------

    "Discount Amount": [
        "discount",
        "discount amount",
        "discount value",
        "discount total",
        "discount value amount",
        "rebate",
        "rebate amount",
        "promotion discount",
        "markdown",
        "markdown amount",
    ],

    "Discount %": [
        "discount %",
        "discount percentage",
        "discount percent",
        "discount rate",
        "discount pct",
        "rebate %",
        "rebate percentage",
    ],

    # --------------------------------------------------------
    # PROFIT
    # --------------------------------------------------------

    "Profit": [
        "profit",
        "profit amount",
        "net profit",
        "gross profit",
        "profit value",
        "operating profit",
        "contribution profit",
        "margin amount",
    ],

    "Profit Margin %": [
        "profit margin",
        "profit margin %",
        "profit margin percentage",
        "profit percentage",
        "margin %",
        "margin percentage",
        "margin percent",
        "gross margin %",
        "gross margin percentage",
    ],

    # --------------------------------------------------------
    # GEOGRAPHY
    # --------------------------------------------------------

    "Country": [
        "country",
        "country name",
        "nation",
        "country code",
    ],

    "State": [
        "state",
        "state name",
        "province",
        "province name",
        "state/province",
        "region state",
    ],

    "City": [
        "city",
        "city name",
        "town",
        "municipality",
    ],

    "Region": [
        "region",
        "sales region",
        "geographic region",
        "geographical region",
        "territory",
        "sales territory",
        "market region",
        "business region",
        "area",
        "zone",
    ],

    "Postal Code": [
        "postal code",
        "postal",
        "zip",
        "zip code",
        "zip/postal code",
        "pin",
        "pin code",
        "pincode",
        "postcode",
    ],

    # --------------------------------------------------------
    # SALES TEAM
    # --------------------------------------------------------

    "Salesperson": [
        "salesperson",
        "sales person",
        "sales rep",
        "sales representative",
        "sales executive",
        "account executive",
        "account manager",
        "relationship manager",
        "business development manager",
        "bdm",
        "sales agent",
        "sales officer",
        "representative",
        "rep",
    ],

    "Sales Manager": [
        "sales manager",
        "sales head",
        "regional manager",
        "territory manager",
        "sales director",
        "sales leader",
    ],

    # --------------------------------------------------------
    # SALES CHANNEL
    # --------------------------------------------------------

    "Sales Channel": [
        "sales channel",
        "channel",
        "order channel",
        "distribution channel",
        "selling channel",
        "sales source",
        "order source",
        "source",
    ],

    # --------------------------------------------------------
    # CUSTOMER SEGMENT
    # --------------------------------------------------------

    "Customer Segment": [
        "customer segment",
        "segment",
        "customer type",
        "customer tier",
        "customer class",
        "account type",
        "client type",
        "business type",
        "customer group",
        "client segment",
    ],

    # --------------------------------------------------------
    # PAYMENT
    # --------------------------------------------------------

    "Payment Method": [
        "payment method",
        "payment type",
        "payment mode",
        "method of payment",
        "payment channel",
        "payment instrument",
    ],

    "Payment Status": [
        "payment status",
        "invoice status",
        "collection status",
        "payment state",
        "collection state",
    ],

    # --------------------------------------------------------
    # ORDER STATUS
    # --------------------------------------------------------

    "Order Status": [
        "order status",
        "sales status",
        "transaction status",
        "order state",
        "status",
        "transaction state",
        "sales order status",
    ],

    # --------------------------------------------------------
    # SHIPPING
    # --------------------------------------------------------

    "Ship Mode": [
        "ship mode",
        "shipping method",
        "shipping mode",
        "delivery method",
        "transport mode",
        "shipping type",
        "delivery type",
        "fulfillment method",
    ],

    "Shipping Cost": [
        "shipping cost",
        "shipping amount",
        "freight",
        "freight amount",
        "delivery cost",
        "transport cost",
        "shipping charge",
        "delivery charge",
    ],

    "Delivery Days": [
        "delivery days",
        "delivery time",
        "lead time",
        "fulfillment days",
        "days to deliver",
        "processing days",
        "shipping days",
        "transit days",
    ],

    # --------------------------------------------------------
    # CURRENCY
    # --------------------------------------------------------

    "Currency": [
        "currency",
        "currency code",
        "transaction currency",
        "currency type",
        "currency name",
        "local currency",
    ],

    "Exchange Rate": [
        "exchange rate",
        "fx rate",
        "conversion rate",
        "currency rate",
        "fx conversion rate",
    ],
}


# ============================================================
# NORMALIZATION
# ============================================================

def normalize_column_name(name):
    """
    Normalize a column name for matching.
    """

    if name is None:
        return ""

    text = str(name).strip().lower()

    replacements = {
        "_": " ",
        "-": " ",
        "/": " ",
        "\\": " ",
        ".": " ",
        "#": " ",
        "%": " percent ",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    text = " ".join(text.split())

    return text


# ============================================================
# EXACT ALIAS MAP
# ============================================================

def build_alias_lookup():
    """
    Build normalized alias → standard column lookup.
    """

    lookup = {}

    for standard, aliases in COLUMN_ALIASES.items():

        # Standard name itself
        lookup[normalize_column_name(standard)] = standard

        for alias in aliases:
            lookup[normalize_column_name(alias)] = standard

    return lookup


ALIAS_LOOKUP = build_alias_lookup()


# ============================================================
# FUZZY SCORE
# ============================================================

def fuzzy_score(source, target):
    """
    Return similarity score between 0 and 1.
    """

    return SequenceMatcher(
        None,
        normalize_column_name(source),
        normalize_column_name(target),
    ).ratio()


# ============================================================
# FIND BEST MATCH
# ============================================================

def find_best_match(column_name):
    """
    Determine the most likely standardized column.

    Returns:
        {
            "standard": "...",
            "confidence": 0.98,
            "method": "exact"
        }
    """

    normalized = normalize_column_name(column_name)

    # --------------------------------------------------------
    # Exact alias
    # --------------------------------------------------------

    if normalized in ALIAS_LOOKUP:

        return {
            "standard": ALIAS_LOOKUP[normalized],
            "confidence": 1.00,
            "method": "exact",
        }

    # --------------------------------------------------------
    # Fuzzy matching
    # --------------------------------------------------------

    best_standard = None
    best_score = 0

    for standard, aliases in COLUMN_ALIASES.items():

        candidates = [standard] + aliases

        for candidate in candidates:

            score = fuzzy_score(
                column_name,
                candidate
            )

            if score > best_score:

                best_score = score
                best_standard = standard

    # --------------------------------------------------------
    # Confidence threshold
    # --------------------------------------------------------

    if best_score >= 0.88:

        return {
            "standard": best_standard,
            "confidence": best_score,
            "method": "fuzzy",
        }

    if best_score >= 0.72:

        return {
            "standard": best_standard,
            "confidence": best_score,
            "method": "possible",
        }

    return {
        "standard": None,
        "confidence": best_score,
        "method": "unmapped",
    }


# ============================================================
# DETECT COLUMNS
# ============================================================

def detect_columns(df):
    """
    Detect standardized columns for an uploaded dataframe.
    """

    results = []

    used_standard_columns = set()

    for original_column in df.columns:

        match = find_best_match(
            original_column
        )

        standard = match["standard"]

        # ----------------------------------------------------
        # Prevent duplicate mappings
        # ----------------------------------------------------

        if standard in used_standard_columns:

            match = {
                "standard": None,
                "confidence": 0,
                "method": "duplicate",
            }

        elif standard:

            used_standard_columns.add(
                standard
            )

        results.append({
            "original": original_column,
            "standard": match["standard"],
            "confidence": match["confidence"],
            "method": match["method"],
        })

    return pd.DataFrame(results)


# ============================================================
# DATA TYPE CONVERSION
# ============================================================

def clean_numeric_series(series):
    """
    Convert financial/numeric values safely.

    Handles:
        ₹ 1,000
        $1,000
        1,000.50
        10%
    """

    if series is None:
        return series

    if pd.api.types.is_numeric_dtype(series):
        return series

    cleaned = (
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("₹", "", regex=False)
        .str.replace("$", "", regex=False)
        .str.replace("€", "", regex=False)
        .str.replace("£", "", regex=False)
        .str.replace("%", "", regex=False)
        .str.strip()
    )

    return pd.to_numeric(
        cleaned,
        errors="coerce"
    ).fillna(0)


# ============================================================
# STANDARDIZE DATAFRAME
# ============================================================

def standardize_dataframe(
    df,
    mapping_df
):
    """
    Convert uploaded dataframe into standardized schema.
    """

    standardized = pd.DataFrame(
        index=df.index
    )

    # --------------------------------------------------------
    # Copy mapped columns
    # --------------------------------------------------------

    for _, row in mapping_df.iterrows():

        original = row["original"]
        standard = row["standard"]

        if (
            standard
            and original in df.columns
            and standard not in standardized.columns
        ):

            standardized[standard] = df[
                original
            ].copy()

    # --------------------------------------------------------
    # Date fields
    # --------------------------------------------------------

    date_columns = [
        "Invoice Date",
        "Ship Date",
        "Delivery Date",
    ]

    for column in date_columns:

        if column in standardized.columns:

            standardized[column] = pd.to_datetime(
                standardized[column],
                errors="coerce"
            )

    # --------------------------------------------------------
    # Numeric fields
    # --------------------------------------------------------

    numeric_columns = [
        "Quantity",
        "Unit Price",
        "Unit Cost",
        "Net Sales",
        "Gross Sales",
        "Discount Amount",
        "Discount %",
        "Profit",
        "Profit Margin %",
        "Shipping Cost",
        "Delivery Days",
        "Exchange Rate",
    ]

    for column in numeric_columns:

        if column in standardized.columns:

            standardized[column] = clean_numeric_series(
                standardized[column]
            )

    # --------------------------------------------------------
    # Calculate Net Sales when possible
    # --------------------------------------------------------

    if "Net Sales" not in standardized.columns:

        if (
            "Quantity" in standardized.columns
            and "Unit Price" in standardized.columns
        ):

            standardized["Net Sales"] = (
                standardized["Quantity"]
                * standardized["Unit Price"]
            )

    # --------------------------------------------------------
    # Calculate Profit when possible
    # --------------------------------------------------------

    if "Profit" not in standardized.columns:

        if (
            "Net Sales" in standardized.columns
            and "Unit Cost" in standardized.columns
            and "Quantity" in standardized.columns
        ):

            standardized["Profit"] = (
                standardized["Net Sales"]
                - (
                    standardized["Unit Cost"]
                    * standardized["Quantity"]
                )
            )

    # --------------------------------------------------------
    # Calculate Profit Margin
    # --------------------------------------------------------

    if "Profit Margin %" not in standardized.columns:

        if (
            "Profit" in standardized.columns
            and "Net Sales" in standardized.columns
        ):

            standardized["Profit Margin %"] = (
                standardized["Profit"]
                / standardized["Net Sales"].replace(
                    0,
                    pd.NA
                )
                * 100
            ).fillna(0)

    # --------------------------------------------------------
    # Generate Invoice No if missing
    # --------------------------------------------------------

    if "Invoice No" not in standardized.columns:

        standardized["Invoice No"] = [
            f"ROW-{i + 1:06d}"
            for i in range(len(standardized))
        ]

    # --------------------------------------------------------
    # Optional text defaults
    # --------------------------------------------------------

    text_defaults = {
        "Product ID": "N/A",
        "Category": "Uncategorized",
        "Sub-Category": "N/A",
        "Brand": "Unknown",
        "Customer ID": "N/A",
        "Customer Name": "Unknown Customer",
        "Country": "Unknown",
        "State": "Unknown",
        "City": "Unknown",
        "Region": "Unknown",
        "Postal Code": "N/A",
        "Salesperson": "Unknown",
        "Sales Manager": "Unknown",
        "Sales Channel": "Unknown",
        "Customer Segment": "Unknown",
        "Payment Method": "Unknown",
        "Payment Status": "Unknown",
        "Order Status": "Unknown",
        "Ship Mode": "Unknown",
        "Currency": "Unknown",
    }

    for column, default in text_defaults.items():

        if column not in standardized.columns:

            standardized[column] = default

    # --------------------------------------------------------
    # Numeric defaults
    # --------------------------------------------------------

    numeric_defaults = [
        "Quantity",
        "Unit Price",
        "Unit Cost",
        "Net Sales",
        "Gross Sales",
        "Discount Amount",
        "Discount %",
        "Profit",
        "Profit Margin %",
        "Shipping Cost",
        "Delivery Days",
        "Exchange Rate",
    ]

    for column in numeric_defaults:

        if column not in standardized.columns:

            standardized[column] = 0

    # --------------------------------------------------------
    # Product fallback
    # --------------------------------------------------------

    if (
        "Product" not in standardized.columns
        or standardized["Product"].isna().all()
    ):

        standardized["Product"] = (
            standardized["Category"]
            .astype(str)
        )

    standardized["Product"] = (
        standardized["Product"]
        .fillna("Unknown Product")
        .astype(str)
        .replace(
            "",
            "Unknown Product"
        )
    )

    # --------------------------------------------------------
    # Required date validation
    # --------------------------------------------------------

    if "Invoice Date" in standardized.columns:

        standardized["Invoice Date"] = pd.to_datetime(
            standardized["Invoice Date"],
            errors="coerce"
        )

    # --------------------------------------------------------
    # Column ordering
    # --------------------------------------------------------

    ordered_columns = [
        column
        for column in STANDARD_COLUMNS
        if column in standardized.columns
    ]

    remaining_columns = [
        column
        for column in standardized.columns
        if column not in ordered_columns
    ]

    standardized = standardized[
        ordered_columns + remaining_columns
    ]

    return standardized


# ============================================================
# VALIDATE DATASET
# ============================================================

def validate_standardized_dataframe(df):
    """
    Validate standardized dataset.

    Returns:
        errors
        warnings
    """

    errors = []
    warnings = []

    # --------------------------------------------------------
    # Empty dataset
    # --------------------------------------------------------

    if df is None or len(df) == 0:

        errors.append(
            "The uploaded dataset is empty."
        )

        return errors, warnings

    # --------------------------------------------------------
    # Required columns
    # --------------------------------------------------------

    for column in REQUIRED_COLUMNS:

        if column not in df.columns:

            errors.append(
                f"Required column missing: {column}"
            )

    # --------------------------------------------------------
    # Net Sales
    # --------------------------------------------------------

    if "Net Sales" in df.columns:

        if (
            df["Net Sales"]
            .abs()
            .sum()
            == 0
        ):

            errors.append(
                "Net Sales contains no usable values."
            )

    # --------------------------------------------------------
    # Product
    # --------------------------------------------------------

    if "Product" in df.columns:

        if (
            df["Product"]
            .astype(str)
            .str.strip()
            .eq("")
            .all()
        ):

            errors.append(
                "Product column contains no usable product names."
            )

    # --------------------------------------------------------
    # Dates
    # --------------------------------------------------------

    if "Invoice Date" in df.columns:

        invalid_dates = (
            df["Invoice Date"]
            .isna()
            .sum()
        )

        if invalid_dates > 0:

            percentage = (
                invalid_dates
                / len(df)
                * 100
            )

            warnings.append(
                f"{invalid_dates:,} rows "
                f"({percentage:.1f}%) have invalid dates."
            )

    # --------------------------------------------------------
    # Missing values
    # --------------------------------------------------------

    for column in [
        "Product",
        "Net Sales",
        "Quantity",
    ]:

        if column in df.columns:

            missing = (
                df[column]
                .isna()
                .sum()
            )

            if missing > 0:

                warnings.append(
                    f"{column}: "
                    f"{missing:,} missing values."
                )

    return errors, warnings


# ============================================================
# FORMAT CONFIDENCE
# ============================================================

def confidence_label(confidence):
    """
    Human-readable confidence.
    """

    if confidence >= 0.95:
        return "🟢 Very High"

    if confidence >= 0.85:
        return "🟢 High"

    if confidence >= 0.72:
        return "🟡 Medium"

    return "🔴 Low"


# ============================================================
# STREAMLIT MAPPING UI
# ============================================================

def show_mapping_ui(df):
    """
    Display Universal Column Mapping interface.

    Returns:
        standardized dataframe
        mapping dataframe
        confirmed boolean
    """

    st.subheader(
        "🔍 Universal Dataset Mapping"
    )

    st.caption(
        "Smart Sales Analyzer automatically identifies "
        "common sales, customer, product, financial, "
        "geographic and operational columns."
    )

    detected = detect_columns(df)

    # --------------------------------------------------------
    # Mapping editor
    # --------------------------------------------------------

    standard_options = [
        "Ignore"
    ] + list(STANDARD_COLUMNS.keys())

    editable = detected.copy()

    editable["Mapped Column"] = editable[
        "standard"
    ].fillna("Ignore")

    editable["Confidence"] = editable[
        "confidence"
    ].apply(confidence_label)

    display_df = editable[
        [
            "original",
            "Mapped Column",
            "Confidence",
        ]
    ].copy()

    display_df.columns = [
        "Your Excel Column",
        "Detected As",
        "Confidence",
    ]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
    )

    # --------------------------------------------------------
    # Manual correction
    # --------------------------------------------------------

    st.markdown(
        "### ✏️ Review / Correct Mapping"
    )

    mapping_values = {}

    for index, row in detected.iterrows():

        original = row["original"]
        detected_standard = row["standard"]

        default_value = (
            detected_standard
            if detected_standard
            in STANDARD_COLUMNS
            else "Ignore"
        )

        options = standard_options

        try:
            default_index = options.index(
                default_value
            )
        except ValueError:
            default_index = 0

        selected = st.selectbox(
            original,
            options,
            index=default_index,
            key=f"column_mapping_{index}",
        )

        mapping_values[original] = (
            None
            if selected == "Ignore"
            else selected
        )

    # --------------------------------------------------------
    # Required column check
    # --------------------------------------------------------

    mapped_required = set(
        value
        for value in mapping_values.values()
        if value
    )

    missing_required = [
        column
        for column in REQUIRED_COLUMNS
        if column not in mapped_required
    ]

    if missing_required:

        st.warning(
            "⚠️ The following important columns "
            "could not yet be mapped: "
            + ", ".join(missing_required)
        )

    else:

        st.success(
            "✅ All required columns are mapped."
        )

    # --------------------------------------------------------
    # Confirm mapping
    # --------------------------------------------------------

    confirmed = st.button(
        "✅ Confirm Mapping & Analyze Dataset",
        type="primary",
        use_container_width=True,
    )

    if not confirmed:

        return None, None, False

    mapping_rows = []

    for original, standard in mapping_values.items():

        mapping_rows.append({
            "original": original,
            "standard": standard,
            "confidence": 1.0,
            "method": "user-confirmed",
        })

    mapping_df = pd.DataFrame(
        mapping_rows
    )

    standardized_df = standardize_dataframe(
        df,
        mapping_df
    )

    errors, warnings = (
        validate_standardized_dataframe(
            standardized_df
        )
    )

    for warning in warnings:

        st.warning(
            f"⚠️ {warning}"
        )

    if errors:

        for error in errors:

            st.error(
                f"❌ {error}"
            )

        return None, mapping_df, False

    st.success(
        "🎉 Dataset successfully standardized."
    )

    return (
        standardized_df,
        mapping_df,
        True,
    )