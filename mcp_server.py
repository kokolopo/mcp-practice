from mcp.server.fastmcp import FastMCP
import time

# 1. Inisialisasi FastMCP
# Beri nama server Anda, misalnya "SimpleTools"
mcp = FastMCP("SimpleTools")

# 2. Definisikan Tools Anda
# Gunakan decorator @mcp.tool() untuk mendaftarkan fungsi. 
# Docstring akan digunakan sebagai deskripsi tool oleh LLM.

@mcp.tool()
def get_current_time(timezone: str) -> str:
    """Mengembalikan waktu dan tanggal saat ini untuk zona waktu yang diberikan. 
    Input harus berupa string zona waktu yang valid, seperti 'Asia/Jakarta' atau 'America/New_York'."""
    try:
        from datetime import datetime
        import pytz
        tz = pytz.timezone(timezone)
        now = datetime.now(tz)
        return f"Waktu di {timezone} saat ini adalah {now.strftime('%Y-%m-%d %H:%M:%S')}"
    except Exception as e:
        return f"Error: Tidak dapat menemukan zona waktu '{timezone}'. Coba format yang berbeda."

@mcp.tool()
def multiply_two_numbers(a: int, b: int) -> int:
    """Mengalikan dua bilangan bulat (integer)."""
    return a * b

# 3. Jalankan Server
if __name__ == "__main__":
    # Server akan dijalankan menggunakan transport 'stdio' (standard input/output),
    # yang cocok untuk pengujian lokal dengan klien LangGraph.
    print("MCP Server 'SimpleTools' dimulai (Transport: stdio)...")
    mcp.run(transport="stdio")