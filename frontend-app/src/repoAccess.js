export const DEMO_REPOSITORY = "saksham-1326/Cloud-Byte-XL-Project";
export const DEMO_REPOSITORIES = Object.freeze([DEMO_REPOSITORY, "IshitaNainwal/devops-exercises"]);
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
