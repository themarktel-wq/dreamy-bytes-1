# Material Price Shock Sheet: Which Products Fall Below Margin?

An Excel / Google Sheets workbook for makers (candles, soap, jewellery, textiles and similar) with 10 to 60 products and up to 100 materials. List your materials once, write each product's recipe, and change a supplier price in one cell: every product that uses that material is re-costed at once, and a reprice list shows which products fall below your target margin and the price each would need. No macros, no add-ins, no subscription.

## What you get
- **Materials:** ID, name, unit, pack price, pack quantity, waste % and supplier; the unit cost (price / (quantity x (1 - waste))) fills itself. Room for 100 materials.
- **Recipes:** one line per material used by a product (product, material ID, quantity per batch); up to 300 lines. Unknown material IDs are flagged.
- **Products:** batch yield, labour minutes per batch, wage per hour, overhead (an amount per unit, a percent of materials, or both), packaging, retail price, wholesale price and target margin; up to 60 products.
- **Costing:** materials, labour, overhead and packaging per unit, total cost per unit, retail and wholesale margin, the retail price needed for your target margin, a flag (OK, Below target, Loss) and a reference check of wholesale against 2 x cost.
- **Shock:** enter up to three materials with a new pack price or a percentage rise. See each product's cost and margin before and after, the change, the price needed for your target and the increase over today's price, and a reprice list of every product below its target margin after the shock.
- Start Here sheet with instructions. Twelve fictional sample materials and eight sample products (marked SAMPLE); the sample shock is a 20% rise in soy wax. Clear the shock cells to go back to today's prices.

## Who it is for
Makers and small producers who sell candles, soap, jewellery, textiles or similar and want to know in one step which products lose margin when a supplier raises a price.

## Good to know
- Sample prices, recipes and margins are fictional examples: replace them with your own.
- Total cost per unit = materials + labour + overhead + packaging; margin = (price - cost) / price; price needed = cost / (1 - target margin). The "2 x cost" column is only a reference check against the common keystone rule of thumb, not a recommendation.
- No dynamic-array functions are used; works in Excel 2016 and later, Google Sheets and LibreOffice. Verified by recalculating in LibreOffice; not opened in Excel or Google Sheets in this build.

Price: Rs 6,720 (USD 24)
