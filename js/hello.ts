/**
 * Smoke test: confirms `deno run https://tools.mannino.dev/js/...` works.
 *
 * Usage: deno run https://tools.mannino.dev/js/hello.ts [name]
 */
console.log(`hello, ${Deno.args[0] ?? "world"}, from tools.mannino.dev`);
