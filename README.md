# UnlimitedBD Blender Render Worker

Created and owned by Shoukhin.

Run one bounded Blender background render job against an explicitly trusted .blend file, saving frames to a fresh local job directory.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the example to inspect a job plan. To execute, use python tool.py example.json --blender /operator/selected/blender --scene trusted.blend --output new-job-dir. Use a dedicated local trusted Blender installation. The tool does not start a remote render service or select GPUs.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Inclusive frame range, optional output dimensions, and operator-supplied Blender executable and trusted scene path.

Output: Dry-run job plan or PNG output frames from a CPU Cycles worker, with actual output file count.

Limitations: Trusted scene files only; disabling automatic Python execution is not a sandbox. No network dispatch, GPU allocation, arbitrary client scripts or encoding. At most 12 frames, 512 pixels per dimension, 2 CPU threads and one Cycles sample; job timeout 120 seconds.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Blender #RenderWorker #RenderFarm #Animation #JobRunner #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
