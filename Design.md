# Design idea

- This document contains the design for the future of this particular project.

## Key goals

* Make the day to day operations simpler.




### Transportation
*  Just this info : Yes or No (Green or Red)
    * Need to preserve randomness but avoid the downside of waiting long in snow or similar.


### Weather Data
* Weather UX could be good too but it could be a seperate app in itself.
    * **Indoor climate (Optional)**
        * ESP32 - Zephyr RTOS (publishes Temperature/Humidity Values in Living Room/Bed Room)
    * **Outdoor climate**
        * Open Weather API - For City 
    * **Finance Tracker**
        * Local only Spreadsheet Knowledge - Manually Updated.
        * Financial Health Warnings (if any)


### Habit Tracker
* A simple dashboard showcasing the habit that have been followed vs not followed. Stored in a local DB.

### AI Specific