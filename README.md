# geo_for_streamlit
Create files with simplified geometry for faster use in Streamlit apps.

This repository contains notebooks to create low-resolution grids for making plots of England and Wales for Streamlit apps. The low-res approach is needed to make the app render the plots quickly enough for the users.

Most of the functionality in these notebooks comes from the `traybake` package for converting geometry to the grid.

We create the grid in the Web Mercator coordinate reference system so that it displays correctly on most map tiles. The region boundary polygons are saved in latitude/longitude coordinates for easier use with plotly.