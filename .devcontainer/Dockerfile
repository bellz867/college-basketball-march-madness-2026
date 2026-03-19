FROM ubuntu:24.04

# Prevent interactive prompts during apt-get
ENV DEBIAN_FRONTEND=noninteractive

# Update apt and install basic dev dependencies
RUN apt-get update && apt-get install -y \
    curl \
    git \
    build-essential \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Switch to the default non-root user provided by Ubuntu 24.04
USER ubuntu
WORKDIR /project

# Install uv directly using Astral's installation script
RUN curl -LsSf https://astral.sh/uv/install.sh | sh

# Add uv to the PATH for the ubuntu user
ENV PATH="/home/ubuntu/.local/bin:${PATH}"

# Prevent hardlink warnings when mounting volumes
ENV UV_LINK_MODE=copy

# Tell uv to install Python 3.12 
# and set it as the default for this container
RUN uv python install 3.12

# Clean up the terminal prompt for the ubuntu user
RUN { \
    echo 'export VIRTUAL_ENV_DISABLE_PROMPT=1'; \
    echo 'set_prompt() {'; \
    echo '  local branch=$(git branch --show-current 2>/dev/null)'; \
    echo '  if [ -n "$branch" ]; then'; \
    echo '    PS1="\[\033[33m\]${branch}\[\033[0m\]\n\u@\h:\w\$ "'; \
    echo '  else'; \
    echo '    PS1="\u@\h:\w\$ "'; \
    echo '  fi'; \
    echo '}'; \
    echo 'PROMPT_COMMAND=set_prompt'; \
} >> /home/ubuntu/.bashrc