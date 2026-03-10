#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXECUTABLE="$SCRIPT_DIR/42cleaner.py"

SHELL_NAME=$(basename "$SHELL")

ALIASES="alias 42cleaner='$EXECUTABLE'"

case "$SHELL_NAME" in
    bash)
        CONFIG_FILE="$HOME/.bashrc"
        ;;
    zsh)
        CONFIG_FILE="$HOME/.zshrc"
        ;;
    fish)
        CONFIG_FILE="$HOME/.config/fish/config.fish"
        ALIASES="function 42cleaner; $EXECUTABLE; end"
        ;;
    *)
        echo "Unsupported shell: $SHELL_NAME"
        exit 1
        ;;
esac

echo "$ALIASES" >> "$CONFIG_FILE"

echo "Alias for '42cleaner' added to $CONFIG_FILE"
echo "Please restart your terminal or run 'source $CONFIG_FILE' to apply the changes."
