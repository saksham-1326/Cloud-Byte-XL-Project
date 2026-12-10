export const DEMO_REPOSITORY = "saksham-1326/Cloud-Byte-XL-Project";
const defaultRepositories = [DEMO_REPOSITORY, "IshitaNainwal/devops-exercises"];
const configuredRepositories = import.meta.env?.VITE_ALLOWED_REPOSITORIES;
function configuredAllowlist(value) {
  if (value === undefined) return defaultRepositories;
  const entries = value.split(",").map(repo => repo.trim().toLowerCase());
  const approved = defaultRepositories.filter(repo => entries.includes(repo.toLowerCase()));
  return entries.length === defaultRepositories.length && approved.length === defaultRepositories.length
    ? approved : [];
}

export const APPROVED_REPOSITORIES = Object.freeze(configuredAllowlist(configuredRepositories));
export const DEMO_REPOSITORY_URL = `https://github.com/${DEMO_REPOSITORY}`;

export function normalizeRepositoryUrl(value) {
  if (typeof value !== "string") throw new Error("Enter a GitHub repository URL.");
  const raw = value.trim();
  if (!raw) throw new Error("Enter a GitHub repository URL.");
  const match = /^(?:https:\/\/)?(?:www\.)?github\.com\/([a-z0-9_.-]+)\/([a-z0-9_.-]+)\/?$/i.exec(raw);
  if (!match) throw new Error("Use a standard HTTPS github.com/owner/repository URL.");
  const owner = match[1];
  const repo = match[2].replace(/\.git$/i, "");
  if (!repo || [".", ".."].includes(owner) || [".", ".."].includes(repo)) {
    throw new Error("GitHub URL must have an owner and repository name.");
  }
  return "https://github.com/" + owner + "/" + repo;
}

export function validateDemoRepository(value) {
  const normalized = normalizeRepositoryUrl(value);
  const approved = APPROVED_REPOSITORIES.find(
    repo => ("https://github.com/" + repo).toLowerCase() === normalized.toLowerCase(),
  );
  if (!approved) {
    throw new Error("This public demo supports these repositories: " + APPROVED_REPOSITORIES.join(", ") + ".");
  }
  return "https://github.com/" + approved;
}
