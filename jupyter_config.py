c = get_config()  # noqa

c.MCPExtensionApp.mcp_name = "DATA 730 Jupyter MCP Server"
# 0 = let the OS pick a free port. The stdio proxy finds it by itself.
c.MCPExtensionApp.mcp_port = 0

c.MCPExtensionApp.mcp_tools = [
    # Notebook tools (jupyter-ai-tools)
    "jupyter_ai_tools.toolkits.notebook:read_notebook",
    "jupyter_ai_tools.toolkits.notebook:read_notebook_json",
    "jupyter_ai_tools.toolkits.notebook:read_cell",
    "jupyter_ai_tools.toolkits.notebook:read_cell_json",
    "jupyter_ai_tools.toolkits.notebook:read_cell_image",
    "jupyter_ai_tools.toolkits.notebook:read_cell_nbformat",
    "jupyter_ai_tools.toolkits.notebook:get_cell_id_from_index",
    "jupyter_ai_tools.toolkits.notebook:add_cell",
    "jupyter_ai_tools.toolkits.notebook:insert_cell",
    "jupyter_ai_tools.toolkits.notebook:edit_cell",
    "jupyter_ai_tools.toolkits.notebook:delete_cell",
    "jupyter_ai_tools.toolkits.notebook:get_active_notebook",
    "jupyter_ai_tools.toolkits.notebook:get_active_cell_id",
    "jupyter_ai_tools.toolkits.notebook:select_cell",
    "jupyter_ai_tools.toolkits.notebook:list_available_kernelspecs",
    "jupyter_ai_tools.toolkits.notebook:create_notebook",
    # JupyterLab tools (jupyter-ai-tools)
    "jupyter_ai_tools.toolkits.jupyterlab:open_file",
    "jupyter_ai_tools.toolkits.jupyterlab:run_all_cells",
    "jupyter_ai_tools.toolkits.jupyterlab:run_cell",
    # JupyterLab commands (jupyterlab-commands-toolkit)
    "jupyterlab_commands_toolkit.tools:list_all_commands",
    "jupyterlab_commands_toolkit.tools:execute_command",
]
