
import argparse
import sys
import logging
import io
from pathlib import Path

# TR: Windows terminal encoding sorununu çöz | EN: Fix Windows terminal encoding issue | RU: Исправить проблему кодировки терминала Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except AttributeError:
        # Python < 3.7 için fallback
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from optix.config.config import config
from optix.utils.logging import setup_logging
from optix.network.server import OptixServer

def main():
    parser = argparse.ArgumentParser(description="OPTIX Server - Professional OCR System")
    parser.add_argument("--host", default=None, help="Server host address")
    parser.add_argument("--port", type=int, default=None, help="Server port")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode")
    parser.add_argument("--config-file", help="Path to configuration file")
    parser.add_argument("--no-display", action="store_true", help="Disable image display")

    args = parser.parse_args()
    
    logger = setup_logging(config)
    
    config_override = {}
    if args.host or args.port or args.debug is not None:
        config_override['server'] = {}
        if args.host:
            config_override['server']['host'] = args.host
        if args.port:
            config_override['server']['port'] = args.port
        if args.debug:
            config_override['server']['debug'] = True
    
    if args.no_display:
        if 'server' not in config_override:
            config_override['server'] = {}
        config_override['server']['debug'] = False
    
    try:
        server = OptixServer(config, config_override=config_override)
        logger.info("Starting OPTIX Server")
        logger.info(f"Configuration: {config.to_dict()}")
        server.start()
    except KeyboardInterrupt:
        logger.info("Shutting down server...")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
