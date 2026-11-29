import assets
from loguru import logger
import sys
from datetime import datetime
logger.remove()
logger.add(sys.stdout, format="{time} | {level} | {message}", serialize=True)
logger.add("logs.json", serialize=True)
from datetime import datetime, date


class buildHtml:
    def buildErrorCase(self,out):
        if not out:
            logger.error("Error: Could not build SL details page")
            html = """
            <html>
            <head>
                <title>SL decided to take a break</title>
                <style>
                    body {
                        background-color: #f2f2f2;
                        font-family: Arial, sans-serif;
                        text-align: center;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        height: 100vh;
                    }
                    h1 {
                        color: #ff6347;
                        font-size: 4rem;
                        margin-bottom: 2rem;
                    }
                    p {
                        font-size: 2rem;
                        line-height: 1.5;
                    }
                </style>
                <meta http-equiv="refresh" content="30">
            </head>
            <body>
                <div class="container">
                    <h1>Fika Time!</h1>
                    <p>Get that Coffee!</p>
                </div>
            </body>
            </html>
        <script>
            setTimeout(function(){
                window.location.reload(1);
            }, 6000);
        </script>        
            """
            return html
        
    def base_layout(self):
        html = """
        <html>
        <head>
            <title></title>
            <style>
                .title {
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                }
            </style>
            <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.1.3/css/bootstrap.min.css" integrity="sha384-MCw98/SFnGE8fJT3GXwEOngsV7Zt27NXFoaoApmYm81iuXoPkFOJwJ8ERdknLPMO" crossorigin="anonymous">
            <style>
                body {
                    background-color: #1a202c;
                }
                .container {
                    margin-top: 3rem;
                    width: 100%;
                }
                .list-group-item {
                    margin-top: 0.5rem;
                    border-radius: 0.25rem;
                    background-color: #2d3748;
                    border: none;
                    padding: 1rem;
                    width: 100%;
                }
                .list-group-item:first-child {
                    margin-top: 0;
                }
                .list-group-item h1,
                .list-group-item h2,
                .list-group-item h3 {
                    color: #fff;
                }
                .list-group-item h1 {
                    font-size: 7.5rem;
                }
                .list-group-item h2 {
                    font-size: 1.75rem;
                }
                .list-group-item h3 {
                    font-size: 1.25rem;
                }
                .list-group {
                    max-width: 100%;
                }
            </style>
        </head>
        <body>
        """
        return html
    def weather_ux(self,html):
        html += """
                <a class="weatherwidget-io" href="https://forecast7.com/en/59d4417d94/sollentuna/" data-label_1="Tǎby" data-label_2="WEATHER" data-theme="original" >Tǎby WEATHER</a>
        <script>
        !function(d,s,id){var js,fjs=d.getElementsByTagName(s)[0];if(!d.getElementById(id)){js=d.createElement(s);js.id=id;js.src='https://weatherwidget.io/js/widget.min.js';fjs.parentNode.insertBefore(js,fjs);}}(document,'script','weatherwidget-io-js');
        </script>
        """
        
        return html

    def create_div(self,html):
        html += """
            <div>
        """
        return html

    def sl_ux(self, html, out):
        """Build the SL transport display section"""
        html += """
            <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; width: 100%;">
                <div class="list-group" style="width: 80%; max-width: 800px;">
        """
        
        # Group departures by destination
        out_dict = {}
        for dep in out:
            if dep[0] not in out_dict:
                out_dict[dep[0]] = [dep[1]]
            else:
                out_dict[dep[0]].append(dep[1])
        
        # Build HTML for each destination group
        for key, deps in out_dict.items():
            if not key:
                continue

            first_shown = False
            for i, dep in enumerate(deps):
                # Color code based on departure urgency
                if dep == "Nu" or dep == "Now":
                    color = assets.ColorsInHex.RED
                elif dep[-3:] == "min":
                    try:
                        min_val = int(dep.split()[0])
                        color = assets.ColorsInHex.GREEN if min_val <= 10 else assets.ColorsInHex.BLUE
                    except ValueError:
                        color = assets.ColorsInHex.BLUE
                else:
                    # Clock time format e.g. "20:36"
                    color = assets.ColorsInHex.GRAY

                if not first_shown:
                    html += f"""
                    <li class='list-group-item' style="height: 100%; display: flex; align-items: center; justify-content: center; padding: 2rem;">
                        <h1 style='display: inline-block; font-size: 4rem; color: #ffa500;'>{key} <span style='color: {color};'>{dep}</span> </h1>
                    """
                    first_shown = True
                else:
                    html += f"<span style='color: {color}; margin-left: 1rem;'>{dep}</span> "
            
            if first_shown:
                html += """
                    </li>
                """
            
        html += """
                </div>
            </div>
            
            <script>
            setTimeout(function(){
                window.location.reload(1);
            }, 25000);
            </script>
        """
    
        return html

    def inventory_ux(self,html,names):
        
        logger.error("Came here")
        html += f"""
        <div style="display: inline-block; vertical-align: top; width: calc(30% - 20px); float: right; background-color: #ffffe0; padding: 1px; border-radius: 1px; box-shadow: 0 2px 4px 0 rgba(0,0,0,0.2); text-align: right;">
            <div style="width: 100%;">
                <p style="margin-bottom: 0; font-size: 1rem;">
                <h2 style="margin: 0.5rem 0; color: #ff0000;"><span style="color: #ff0000; font-size: 1.5rem; margin-right: 0.5rem; display: inline-block;"><svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-alert-triangle"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="9.01"></line><line x1="12" y1="15" x2="12.01" y2="15"></line></svg></span><i class="fas fa-triangle-exclamation" style="color: #ff0000;"></i> Overdue Items</h2>
                </p>
                <ul style="list-style: none; padding: 0; margin: 0 10px;">
                {"".join([f"<li style='margin-bottom: 0.5rem; font-size: 1.2rem;'><i class='fas fa-exclamation-circle' style='color: #ffcc00;'></i> {index + 1}. {name}</li>" for index, name in enumerate(names[:10])])}
                </ul>
            </div>
        </div>
        """
        return html
    
    def updated_ux(self,html,current_time, date_today):
        html += f"""
        <div style="width: 100%; text-align: center;">
            <p class='list-group-item' style='background-color: #45aaf2; color: #fff; margin: 0;'>
                Last updated: {current_time}, {date_today}
            </p>
        </div>
        """
        return html

    def close_div(self,html):
        html+=f"""
        </div>
        """
        return html
    def close_html(self,html):
        html+=f"""
        </body>
        </html>
        """
        return html

    def __init__(self):
        pass
    def build_UI(self, out, current_time, date_today, names):
        """Build the complete UI with proper layout"""
        html = self.base_layout()
        
        # Weather widget
        html = self.weather_ux(html)
        
        # Main content container
        html = self.create_div(html)  # outer container
        
        # SL Transport section
        html = self.create_div(html)  # transport container
        html = self.sl_ux(html, out)
        html = self.close_div(html)  # close transport container
        
        # Inventory section (overdue items)
        if names:
            html = self.inventory_ux(html, names)
        
        html = self.close_div(html)  # close outer container
        
        # Update timestamp
        html = self.updated_ux(html, current_time, date_today)
        html = self.close_html(html)
        
        return html

