import http.server
import socketserver
import urllib.request
import json

def get_latest_stories():
    print("Homepage scraping failed due to blocking. Using the official Time.com RSS feed...")
    
    RSS_URL = "http://feeds.feedburner.com/time/topstories"
    
    stories = []
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36',
        }
        
        req = urllib.request.Request(RSS_URL, headers=headers)
        
        with urllib.request.urlopen(req) as response:
            xml_content = response.read().decode('utf-8', errors='ignore')

        items = xml_content.split('<item>')[1:]
        
        for item_str in items:
            if len(stories) >= 6:
                break

            title = ""
            link = ""

            title_start_tag = '<title>'
            title_end_tag = '</title>'
            title_start_index = item_str.find(title_start_tag)
            if title_start_index != -1:
                title_end_index = item_str.find(title_end_tag, title_start_index)
                if title_end_index != -1:
                    title = item_str[title_start_index + len(title_start_tag) : title_end_index]
                    title = title.replace('&#8216;', '‘').replace('&#8217;', '’').replace('&quot;', '"').replace('&amp;', '&')

            link_start_tag = '<link>'
            link_end_tag = '</link>'
            link_start_index = item_str.find(link_start_tag)
            if link_start_index != -1:
                link_end_index = item_str.find(link_end_tag, link_start_index)
                if link_end_index != -1:
                    link = item_str[link_start_index + len(link_start_tag) : link_end_index]
            
            if title and link:
                stories.append({"title": title, "link": link})
                    
    except Exception as e:
        print(f"An unexpected error occurred while processing the RSS feed: {e}")
        return []

    print(f"Successfully extracted {len(stories)} stories from the RSS feed.")
    return stories

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/getTimeStories':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            latest_stories = get_latest_stories()
            json_response = json.dumps(latest_stories, indent=2)
            self.wfile.write(json_response.encode('utf-8'))
        else:
            if self.path == '/favicon.ico':
                self.send_response(204)
                self.end_headers()
            else:
                self.send_response(404)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(b"404 Not Found: Please use the /getTimeStories endpoint.")

PORT = 8000

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
        print(f"Server starting on http://localhost:{PORT}")
        print("Open your browser and navigate to http://localhost:8000/getTimeStories")
        httpd.serve_forever()