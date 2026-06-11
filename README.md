# Clothing Catalog

a simple Django web application for a clothing product catalog.

## Features

view clothing products;
view product details;
add new products;
delete products with confirmation;
manage data through Django admin.

## Models

my project includes four models:

Category — clothing category;
Tag — product tag;
ClothingSpecs — clothing specifications;
Product — clothing product.

my project uses three types of relationships:

one-to-many: category → product;
one-to-one: product → clothingspecs;
many-to-many: product ↔ tag.