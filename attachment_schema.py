from kor import Number, Object, Text

product_line_items_schema = Object(
    id="product_line_items",
    description="Extract all line item information from the text. Information includes product details, part number, spell-corrected product description, unit of measurement (uom), quantity, unit price, and currency. The uom and quantity can be found near the product details. A line item can extend information from multiple lines and can also have some parts on the next page. Exclude lines with shipping, facility, parts facility, tax, freight, and location from product line items. The product line items can be found on all pages, including tables. The information should be extracted in the order it appears and should include all relevant details for each line item without mixing or omitting information.",
    attributes=[
        Text(
            id="uom",
            description="Extract the unit of measurement for each product from the text. The unit of measurement can be in various forms such as each, roll, rolls, box, boxes, pack, packs, piece, set, kit, bundle, pk. If not found, return an empty string.",
        ),
        Text(
            id="currency",
            description="Extract the currency of the product from the text. The currency should be represented as a string, if no currency is mentioned, infer from the text, if possible. If not found, return an empty string.",
        ),
        Number(
            id="quantity",
            description="Extract the quantity of the product from the text. Convert alphabetical numbers to numerical values for ease of processing. If not found, return 1.",
        ),
        Number(
            id="unit_price",
            description="Extract the unit price of the product from the text. The unit price should be represented as a number, excluding the currency symbol. If not found, return an empty string.",
        ),
        Text(
            id="part_numbers",
            description="Extract the part number from the text. The part number could be labeled as part number, product number, WTC, material number, PART, MPN #, item number, item id, manufacturer part number, item #, model number, model #, Vendor Material No and Your material number. Once identified as one of these labels, include all these, separating them with a comma if there are multiple, don't include the labels ('part number:', etc.), only have the values. Exclude details such as PO numbers, serial number, price, unit of measurement (uom), quantity, and product description.",
        ),
        Text(
            id="product_description",
            description="Extract the product description from the text. The product description should include the product name, product description and attributes (size, colour, material, type, length, Type Designation, Dimension, Operating voltage and other product attributes such as Height, Width, Voltage type etc. ), include all these, separating them with a comma if there are multiple. Exclude details such as purchase order (PO) numbers, serial number, price, unit of measurement, uom, quantity, part number, product number, WTC, material number, PART, MPN #, item number, item id, manufacturer part number, Delivery Date, item #, vendor material number, shipping instructions, comments, notes, Account number and Release Detail.",
        ),
        Text(
            id="spell_corrected_product_description",
            description="Correct any spelling errors, common typing errors, abbreviations, and product-specific jargons in the extracted product details. Use the context of the text to determine the correct spelling. This field is to ensure the accuracy and readability of the product details.",
        ),
    ],
    examples=[
        (
            """FACILITY - PARTS    FACILITY - PARTS 10/02/2023     1.00      EA $520.0000   $520.00
                Model #: WBB806593 - MPN #: 85-5 - Morse« Model 85-5 PailPROTM Below-Hook 5 Gallon Pail-Karrier - 200 Lb. Capacity""",
            (
                {
                    "uom": "EA",
                    "currency": "USD",
                    "quantity": 1,
                    "unit_price": 520.00,
                    "part_numbers": "Model #: WBB806593, MPN #: 85-5",
                    "product_description": "Morse« Model 85-5 PailPROTM Below-Hook 5 Gallon Pail-Karrier - 200 Lb. Capacity",
                    "spell_corrected_product_description": "Morse Model 85-5 PailPRO Below-Hook 5 Gallon Pail-Karrier - 200 Lb. Capacity",
                }
            ),
        ),
        (
            "WTC:7000517 DISC FLAP CGW#42325 4-1/2 x7/8 ABR47015",
            (
                {
                    "uom": "",
                    "currency": "",
                    "quantity": 1,
                    "unit_price": "",
                    "part_numbers": "WTC:7000517, CGW#42325, ABR47015",
                    "product_description": "DISC FLAP 4-1/2 x7/8",
                    "spell_corrected_product_description": "DISC FLAP 4-1/2 x7/8",
                },
            ),
        ),
        (
            """Line # No. Schedule Lines Part #
                Customer Part # Type
                Return
                Revision Level Qty (Unit)
                Need By
                Unit Price Subtotal r
                L
                O
                C
                at
                ion
                1
                Not Available
                Description: Vikan.06159.Wall Bracket. 240mm, Black
                Material
                3 (EA)
                2 Oct 2023 $31.95 USD $95.85 USD
                STATUS
                3""",
            (
                {
                    "uom": "EA",
                    "currency": "USD",
                    "quantity": 3,
                    "unit_price": 31.95,
                    "part_numbers": "",
                    "product_description": "Vikan.06159.Wall Bracket. 240mm, Black",
                    "spell_corrected_product_description": "Vikan.06159.Wall Bracket. 240mm, Black",
                }
            ),
        ),
        (
            """
                                        Delivery date 08/23/2023        NaN
            00001                                                 9.117-212.0       1 PC  87.2400 /1 PC                 87.24
                                    CONTROLLER KDS PINBOARD FOR MODELS - 641        NaN
            NaN   Previous material number: RP8392 Your material no. RP8392        NaN            NaN
            """,
            (
                {
                    "uom": "PC",
                    "currency": "",
                    "quantity": 1,
                    "unit_price": 87.24,
                    "part_numbers": "9.117-212.0, Previous material number: RP8392, Your material no. RP8392",
                    "product_description": "CONTROLLER KDS PINBOARD FOR MODELS - 641",
                    "spell_corrected_product_description": "CONTROLLER KDS PINBOARD FOR MODELS - 641",
                }
            ),
        ),
        (
            """
                                                           0   1     2       3         4
                                                 Description Qty   Uom    Cost     Total
                               5/8 J-Channel | Glacier White  46    EA   $4.20   $193.20
                               5/8 J-Channel | Glacier White   8    EA   $4.20    $33.60
            """,
            (
                {
                    "uom": "EA",
                    "currency": "USD",
                    "quantity": 46,
                    "unit_price": 4.20,
                    "part_numbers": "",
                    "product_description": "5/8 J-Channel, Glacier White",
                    "spell_corrected_product_description": "5/8 J-Channel, Glacier White",
                },
                {
                    "uom": "EA",
                    "currency": "USD",
                    "quantity": 8,
                    "unit_price": 4.20,
                    "part_numbers": "",
                    "product_description": "5/8 J-Channel, Glacier White",
                    "spell_corrected_product_description": "5/8 J-Channel, Glacier White",
                },
            ),
        ),
        (
            """
               Description Qty  UOM    Size Qty On Hand Qty to Buy                                              
                3" wide nylon straps   3 Each 4' & 6'         0     3 each            
            """,
            (
                {
                    "uom": "Each",
                    "currency": "",
                    "quantity": "",
                    "unit_price": "",
                    "part_number": "",
                    "product_description": "500' electric cord",
                    "spell_corrected_product_description": "500' electric cord",
                },
                {
                    "uom": "Each",
                    "currency": "",
                    "quantity": 3,
                    "unit_price": "",
                    "part_number": "",
                    "product_description": " 3 in  wide nylon straps, 4'",
                    "spell_corrected_product_description": "3 in  wide nylon straps, 4'",
                },
                {
                    "uom": "Each",
                    "currency": "",
                    "quantity": 3,
                    "unit_price": "",
                    "part_number": "",
                    "product_description": " 3 in  wide nylon straps, 6'",
                    "spell_corrected_product_description": "3 in  wide nylon straps, 6'",
                },
            ),
        ),
    ],
    many=True,
)

VendorAddress = Object(
    id="vendor",
    description="Extract the 'to' or the 'vendor' address details from the text. Include the name of the location, address, or company, the address lines, city, state, country, zip code, and country code.",
    attributes=[
        Text(
            id="name",
            description="Identify and extract the name of the location, address, customer, cust or company from the 'to' or the 'vendor' section of the address. If not found, leave this field empty.",
        ),
        Text(
            id="address1",
            description="Identify and extract the first line (address line 1) from the 'to' or the 'vendor' section of the address. If not found, leave this field empty.",
        ),
        Text(
            id="address2",
            description="Identify and extract the second line (address line 2) from the 'to' or the 'vendor' section of the address, if present. If not found, leave this field empty.",
        ),
        Text(
            id="address3",
            description="Identify and extract the third line (address line 3) from the 'to' or the 'vendor' section of the address, if present. If not found, leave this field empty.",
        ),
        Text(
            id="city",
            description="Identify and extract the city from the 'to' or the 'vendor' section of the address. It's usually mentioned after the address lines.",
        ),
        Text(
            id="state",
            description="Identify and extract the state from the 'to' or the 'vendor' section of the address. It can be the full state name or a two-letter code.",
        ),
        Text(
            id="country",
            description="Identify and extract the country from the 'to' or the 'vendor' section of the address, if mentioned. If not found, leave this field empty.",
        ),
        Text(
            id="country_code",
            description="Identify and extract the country code (usually a two-letter code) from the 'to' or the 'vendor' section of the address, or infer it from the country name if possible. If not found, leave this field empty.",
        ),
        Text(
            id="zip",
            description="Identify and extract the zip code or postal code from the 'to' or the 'vendor' section of the address. It's usually mentioned after the state or country.",
        ),
    ],
    many=False,
)


BuyingContact = Object(
    id="buyer_contact",
    description="Extract the customer buying contact details from the text. This includes the name, email, and contact number of the buyer contact person. Avoid confusing these details with vendor or salesperson information.",
    attributes=[
        Text(
            id="name",
            description="Identify and extract the name of the buyer contact person, who is typically the individual placing the order. Look for indications in sections labeled 'Invoice remit to', 'remit to', or 'buyer contact'. If not found, return an empty string.",
        ),
        Text(
            id="email",
            description="Identify and extract the email address of the buyer contact person. Search in sections labeled 'Invoice remit to', 'remit to', or 'buyer contact'. If not found, return an empty string.",
        ),
        Text(
            id="contact_number",
            description="Identify and extract the contact number of the buyer contact person, which may be a phone or mobile number. Look in sections labeled 'Invoice remit to', 'remit to', or 'buyer contact'. If not found, return an empty string.",
        ),
    ],
    many=False,
)


BilltoAddress = Object(
    id="bill_to",
    description="Extract the 'bill to' address details from the text. Prioritize 'bill to' information when present. If these are not found, use the company address, but do not consider the vendor's address. Include the name of the location, address, or company, the address lines, city, state, country, zip code, and country code.",
    attributes=[
        Text(
            id="name",
            description="Identify and extract the name of the location, address, customer, cust or company from 'bill to' section of the address. If not found, use the company address name, ensuring it's not the vendor's address.",
        ),
        Text(
            id="address1",
            description="Identify and extract the first line (address line 1) from 'bill to' section of the address. If not found, leave this field empty.",
        ),
        Text(
            id="address2",
            description="Identify and extract the second line (address line 2) from 'bill to' section of the address, if present. If not found, leave this field empty.",
        ),
        Text(
            id="address3",
            description="Identify and extract the third line (address line 3) from 'bill to' section of the address, if present. If not found, leave this field empty.",
        ),
        Text(
            id="city",
            description="Identify and extract the city from 'bill to' section of the address. It's usually mentioned after the address lines.",
        ),
        Text(
            id="state",
            description="Identify and extract the state from 'bill to' section of the address. It can be the full state name or a two-letter code.",
        ),
        Text(
            id="country",
            description="Identify and extract the country from 'bill to' section of the address, if mentioned. If not found, leave this field empty.",
        ),
        Text(
            id="country_code",
            description="Identify and extract the country code (usually a two-letter code) from 'bill to' section of the address, or infer it from the country name if possible. If not found, leave this field empty.",
        ),
        Text(
            id="zip",
            description="Identify and extract the zip code or postal code from 'bill to' section of the address. It's usually mentioned after the state or country.",
        ),
    ],
    many=False,
)


ShippingContact = Object(
    id="shipping_contact",
    description="Extract the customer shipping contact details from the text. This includes the name, email, and contact number of the person responsible for receiving the goods at the customer's end. Focus on the 'ship to', 'delivery contact', or similar sections to find this information.",
    attributes=[
        Text(
            id="name",
            description="Identify and extract the name of the shipping contact, who is the person to be contacted during delivery. This information can be found under sections like 'Shipping contact', 'ship to', 'delivery contact'. Exclude names not related to shipping contact. If not found, return an empty string.",
        ),
        Text(
            id="email",
            description="Identify and extract the email address of the shipping contact, which can be found under sections like 'Shipping contact', 'ship to', 'delivery contact'. Exclude email addresses not related to shipping contact. If not found, return an empty string.",
        ),
        Text(
            id="contact_number",
            description="Identify and extract the contact number of the shipping contact, which can be a phone or mobile number. Search in sections like 'Shipping contact', 'ship to', 'delivery contact'. Exclude contact numbers not related to shipping contact. If not found, return an empty string.",
        ),
    ],
    many=False,
)


ShiptoAddress = Object(
    id="ship_to",
    description="Extract the 'ship to' address details from the text, which are specified for the customer's location. If 'ship to' is not found, do not default to any other address. Include the name of the location, address, or company, the address lines, city, state, country, zip code, and country code, ensuring not to consider the vendor's address.",
    attributes=[
        Text(
            id="name",
            description="Identify and extract the name of the location, address, customer, cust or company from the 'ship to' section of the address. If not found, leave this field empty.",
        ),
        Text(
            id="address1",
            description="Identify and extract the first line (address line 1) from the 'ship to' section of the address. If not found, leave this field empty.",
        ),
        Text(
            id="address2",
            description="Identify and extract the second line (address line 2) from the 'ship to' section of the address, if present. If not found, leave this field empty.",
        ),
        Text(
            id="address3",
            description="Identify and extract the third line (address line 3) from the 'ship to' section of the address, if present. If not found, leave this field empty.",
        ),
        Text(
            id="city",
            description="Identify and extract the city from the 'ship to' section of the address. It's usually mentioned after the address lines.",
        ),
        Text(
            id="state",
            description="Identify and extract the state from the 'ship to' section of the address. It can be the full state name or a two-letter code.",
        ),
        Text(
            id="country",
            description="Identify and extract the country from the 'ship to' section of the address, if mentioned. If not found, leave this field empty.",
        ),
        Text(
            id="country_code",
            description="Identify and extract the country code (usually a two-letter code) from the 'ship to' section of the address, or infer it from the country name if possible. If not found, leave this field empty.",
        ),
        Text(
            id="zip",
            description="Identify and extract the zip code or postal code from the 'ship to' section of the address. It's usually mentioned after the state or country.",
        ),
    ],
    many=False,
)


header_schema = Object(
    id="header",
    description="Analyze the text to identify and extract all relevant details. This includes product line items, purchase order number, requisition number, job number, delivery date, date ordered, shipping instructions, comments, ship via, payment terms, and addresses.",
    attributes=[
        VendorAddress,
        BuyingContact,
        BilltoAddress,
        ShippingContact,
        ShiptoAddress,
        Text(
            id="purchase_order_number",
            description="Identify and extract the purchase order number from the text. Look for labels such as 'PO number', 'PNumber', 'PO#', 'Order No.', 'Purchase ID', or prefixes like 'po-'. Exclude any numbers that are part of other identifiers such as part numbers or unrelated references. If not found, return an empty string.",
            examples=[
                (
                    """PO number/date
                     0900-4502666697 / 902 / 09/21/2023""",
                    "0900-4502666697 / 902 ",
                ),
            ],
        ),
        Text(
            id="job_name",
            description="Identify and extract the job name from the text. Look for labels such as 'job', 'Job number', or 'job no', and extract only the name. Exclude Project Name. If not found, return an empty string.",
        ),
        Text(
            id="job_number",
            description="Identify and extract the job number from the text. Look for labels such as 'job', 'Job number', or 'job no', and extract only the alphanumeric identifier. If not found, return an empty string.",
        ),
        Text(
            id="delivery_date",
            description="Identify and extract the requested delivery date from the text. Look for labels such as 'DATE REQUESTED' and ensure the format is 'mm/dd/yyyy'. Convert relative dates based on the document's date. If there is no year present Extract the latest year. If not found, return an empty string.",
        ),
        Text(
            id="date_ordered",
            description="Identify and extract the date the order was placed from the text. Convert to 'mm/dd/yyyy' format if necessary and look for labels such as 'date order', 'order date', or 'invoice date'. Convert relative dates based on the document's date. If the year is not present Extract the latest year. If not found, return an empty string.",
        ),
        Text(
            id="shipping_instructions",
            description="Identify and extract the shipping instructions from the text. Look for labels such as 'Shipping method', 'Delivery Instructions', 'ROUTING INSTRUCTIONS', or 'Special Instructions'. If not found, return an empty string.",
        ),
        Text(
            id="notes",
            description="Identify and extract any comments or notes related to the order from the text. Exclude irrelevant phrases or conversational messages that are not directly related to the order. If not found, return an empty string.",
        ),
        Text(
            id="ship_via",
            description="Identify and extract the intended method of delivery or pick-up for the order from the text. Look for options such as 'will call', 'pick up', 'truck', or 'ups', and consider any pickup status information mentioned in the email subject line. If multiple methods are mentioned, prioritize the most explicit or recent one. If not found, return an empty string.",
        ),
        Text(
            id="payment_terms",
            description="Identify and extract the payment terms from the text. Look for labels such as 'Payment Terms', 'Terms', or 'Payable' and extract the terms, which could be in forms such as 'Net 30' or 'Due on receipt'. If not found, return an empty string.",
        ),
    ],
    examples=[
        (
            """SINCE 1884 danforth
            JOHN W. DANFORTH COMPANY 300 Colvin Woods Parkway . Tonawanda, New York 14150 · Tel: (716) 832-1940 · Fax: (716) 832-2388
            NO.
            This No must appear on all invoices, chipping memos, bills of lading. packing clips & packages.
            TO:
            SHIP TO:
            318 BASELINE RD
            GRAND ISLAND, NY 14072
            CHRIS BOYD ( 716) 583- 2504
            1
            DATE.
            10/10/23
            JOB NO.
            51094-100
            VENDOR NO.
            Material Cost Code:
            Pipe / Other
            Tin_Shop
            Lighting
            Domestic / Potable Water (Lead Free)
            Other Elements:
            Equipment
            Tin_Field_Equip
            Sub
            Rental/Consumable
            Copies of Submittals Required
            Approval Required Before Shipment
            Approval Not Required
            ORIGINAL ORDER
                            0          1            2                            3        4        5                6
            Date Required at Job  Or Sooner F.O.B. POINT Prepay & Allowed DO NOT SHIP SHIP VIA PAY TERM CONFIRMING ORDER
                        10/12/23 Not Before                   Prepay & Charge COLLECT                   DO NOT DUPLICATE
            Copies of operation, maintenance & Installation Instructions are required for the owner's use. Final Payment will not be made until after these instructions are received.
            Tax Exempt
            Mail hard copy to vendor
            Add Applicable Tax
            Capital Improvement, Tax incl.
            ALLOW SUBSTITUTIONS
            NO SUBSTITUTIONS
            0        1                                2          3           4
            ITEM QUANTITY                      DESCRIPTION UNIT PRICE TOTAL PRICE
                    14 3/8" x " THREADED ROD SCREW HOOK
                    28                     5 HOOK (1" )
                    60'    # 1 DOUBLE - LOOP CHAIN ( 1")
                    14             3/8" × 5" TURNBUCKLE
            Page Total
            1. 'Advise 24 hours in advance of delivery (phone 716-832-1940). No delivery after 3:00 p.m.
            2. All Invoices must be itemized so that freight, start up and other non-taxable items can be identifled.
            Questions regarding this order should be directed to:
            .
            JOHN W. DANFORTH COMPANY
            JOB NUMBER JOB NAME
            Requisitioned By
            CHRIS BOYD
            Rev 3/2013""",
            (
                {
                    "vendor": {
                        "name": "",
                        "address1": "",
                        "address2": "",
                        "address3": "",
                        "city": "",
                        "state": "",
                        "country": "",
                        "country_code": "",
                        "zip": "",
                    },
                    "buyer_contact": {
                        "name": "CHRIS BOYD",
                        "email": "",
                        "contact_number": "(716) 832-1940",
                    },
                    "bill_to": {
                        "name": "JOHN W. DANFORTH COMPANY",
                        "address1": "300 Colvin Woods",
                        "address2": "Parkway",
                        "address3": "",
                        "city": "Tonawanda",
                        "state": "New York",
                        "country": "",
                        "country_code": "",
                        "zip": "14150",
                    },
                    "shipping_contact": {
                        "name": "CHRIS BOYD",
                        "email": "",
                        "contact_number": "(716) 583- 2504",
                    },
                    "ship_to": {
                        "name": "",
                        "address1": "318 BASELINE RD",
                        "address2": "GRAND ISLAND",
                        "address3": "",
                        "city": "",
                        "state": "NY",
                        "country": "",
                        "country_code": "",
                        "zip": "14072",
                    },
                    "purchase_order_number": "",
                    "job_name": "",
                    "job_number": "51094-100",
                    "delivery_date": "10/12/2023",
                    "date_ordered": "10/10/2023",
                    "shipping_instructions": "Advise 24 hours in advance of delivery (phone 716-832-1940). No delivery after 3:00 p.m.",
                    "notes": "",
                    "ship_via": "",
                    "payment_terms": "",
                }
            ),
        ),
    ],
)
