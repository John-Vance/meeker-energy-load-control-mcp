# ⚡ Meeker Energy Load Control MCP Server

An [MCP (Model Context Protocol)](https://modelcontextprotocol.io/) server that provides real-time load control status information from [Meeker Cooperative](https://www.meeker.coop).

## 🔌 What is Load Control?

Meeker Cooperative offers load management programs that help balance electricity demand during peak usage periods. Members who participate can reduce their energy costs while helping maintain grid stability. This MCP server allows AI assistants to check the current status of these programs:

| Program | Description |
|---------|-------------|
| **Electric Vehicle (EV) Charging** | Scheduled charging interruptions for EV participants |
| **Peak Shave Water Heating** | Water heater cycling during peak demand |
| **Dual Fuel Heating** | Switching from electric to backup fuel source |
| **Generators** | Backup generator activation status |

## 🛠️ Installation

### Prerequisites

- Python 3.10+
- [FastMCP](https://github.com/jlowin/fastmcp)

### Setup

```bash
# Clone the repository
git clone https://github.com/John-Vance/meeker-energy-load-control-mcp.git
cd meeker-energy-load-control-mcp

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 🚀 Running the Server

```bash
python server.py
```

The server runs on `http://0.0.0.0:8088` using SSE (Server-Sent Events) transport.

## 📡 MCP Tool

### `get_load_control_status`

Returns the current load control status for all programs.

**Example Response:**

```json
{
  "programs": [
    {
      "program": "EV Charging",
      "probability": "Scheduled",
      "expected_time": "4:00 PM - 8:00 PM"
    },
    {
      "program": "Peak Shave Water Heating",
      "probability": "Likely",
      "expected_time": "5:00 PM - 7:00 PM"
    },
    {
      "program": "Dual Fuel",
      "probability": "None",
      "expected_time": null
    },
    {
      "program": "Generators",
      "probability": "None", 
      "expected_time": null
    }
  ],
  "last_updated": "January 19, 2026 3:45 PM",
  "source_url": "https://www.meeker.coop/load-control-status/"
}
```

**Probability Values:**
- `Scheduled` - Load control is confirmed for the specified time
- `Likely` - High probability of load control
- `Possible` - Load control may occur if conditions warrant
- `None` - No load control expected

## ⚙️ Configuration for LibreChat

Add to your `librechat.yaml`:

```yaml
mcpServers:
  meeker:
    type: sse
    url: http://your-server:8088/sse
```

## 🏃 Running as a Service

### systemd (Linux)

Create `/etc/systemd/system/meeker-load-control-mcp.service`:

```ini
[Unit]
Description=Meeker Energy Load Control MCP Server
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/path/to/meeker-energy-load-control-mcp
ExecStart=/path/to/meeker-energy-load-control-mcp/venv/bin/python server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Then enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable meeker-load-control-mcp
sudo systemctl start meeker-load-control-mcp
```

## 📜 License

MIT License - feel free to use and modify as needed.

## 🔗 Links

- [Meeker Cooperative](https://www.meeker.coop)
- [Load Control Status Page](https://www.meeker.coop/load-control-status/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [FastMCP](https://github.com/jlowin/fastmcp)
