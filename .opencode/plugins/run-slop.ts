import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "run-slop",
  async setup(ctx) {
    await ctx.tool.transform((editor) => {
      editor.add({
        name: "run_slop",
        description:
          "Run a SlopLang (.slop) file with the Sloperator interpreter and return its output.",
        input: {
          type: "object",
          properties: {
            filePath: {
              type: "string",
              description:
                "Path to the .slop file to run (absolute or relative to the project root).",
            },
          },
          required: ["filePath"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input, context) => {
          const { filePath } = input as { filePath: string }

          const proc = Bun.spawn(
            ["uv", "run", "--no-active", "sloperator.py", filePath],
            {
              cwd: ctx.location.directory,
              stdout: "pipe",
              stderr: "pipe",
              signal: context.signal,
            },
          )

          const [stdout, stderr, exitCode] = await Promise.all([
            new Response(proc.stdout).text(),
            new Response(proc.stderr).text(),
            proc.exited,
          ])

          return {
            content: JSON.stringify({ stdout, stderr, exitCode }),
          }
        },
      })
    })
  },
})
