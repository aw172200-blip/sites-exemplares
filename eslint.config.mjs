import js from "@eslint/js";
import { defineConfig, globalIgnores } from "eslint/config";
import quality from "./eslint-rules/index.cjs";

// Projeto só de HTML e JavaScript puro: sem TypeScript, sem camada de banco.
// Regras de tamanho de arquivo e de console vêm das cópias verificadas em eslint-rules/.
export default defineConfig([
  {
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: "script",
      globals: {
        console: "readonly", process: "readonly", require: "readonly", module: "readonly",
        __dirname: "readonly", document: "readonly", window: "readonly", fetch: "readonly",
        URL: "readonly", Intl: "readonly", setTimeout: "readonly", clearTimeout: "readonly",
        requestAnimationFrame: "readonly", matchMedia: "readonly", IntersectionObserver: "readonly",
      },
    },
  },
  js.configs.recommended,
  {
    plugins: { quality },
    rules: {
      "quality/max-lines": ["error", { max: 350 }],
      "quality/no-direct-console": ["error", { logger: "o logger do projeto" }],
    },
  },
  {
    files: ["**/*.mjs"],
    languageOptions: { sourceType: "module" },
  },
  {
    files: ["eslint-rules/**/*.cjs"],
    languageOptions: { sourceType: "commonjs", globals: { module: "readonly", require: "readonly" } },
  },
  globalIgnores(["node_modules/**", ".claude/**", "**/midia/**"]),
]);
