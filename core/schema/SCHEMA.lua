-- SCHEMA.lua - Athena canonical machine-readable state graph.
-- Declarative only: no I/O, no side effects, no host-specific execution.
-- Runtime-agnostic: paths are workspace-relative, never absolute.
-- Declarative graph; tools/schema_validate.py checks a subset of the instance binding. Human mirror: AGENTS.md.

return {
  schema = {
    name = "Athena Continuity",
    version = "1.0.0",
    model = "state_routed_mesh_graph",
    canonical_graph = "schema/SCHEMA.lua",
    binding = "BINDING.schema.json",
    human_graph = "AGENTS.md",
    frontmatter_contract = "uid,class,owner,scope,parent,schema",
  },

  ontology = {
    state   = { location = "root_or_scoped_current_files", mutability = "overwrite_current_value", answers = "what_is_true_now" },
    history = { location = "completed|snapshots|journal", mutability = "append_only", answers = "what_was" },
    library = { location = "knowledge|library", mutability = "curate", answers = "what_is_known_or_reusable" },
  },

  precedence = {
    "host_runtime_system",
    "current_operator_instruction",
    "workspace_AGENTS.md",
    "IDENTITY.md|SOUL.md|WARNING.md",
    "STATE.md",
    "TODO.md",
    "library|tools",
    "history|legacy",
  },

  evidence = {
    states = { "verified", "documented", "inferred", "proposed", "unknown", "stale", "superseded" },
    rule = "attempted_action_is_not_completed_action",
  },

  -- Optional capabilities. Present when the instance enables them, never required.
  optional = {
    heartbeat = { file = "HEARTBEAT.md", ack = "HEARTBEAT_OK", purpose = "periodic proactive check" },
    missions  = { file = "MISSIONS.md", purpose = "strategic layer above the task queue" },
    promptinclude = { file = "AGENTS.promptinclude.md", purpose = "host prompt wiring; harness-dependent" },
  },

  limits = {
    tiers = {
      injected  = { ceiling_chars = 6000,  warn_ratio = 0.80 },
      on_demand = { ceiling_chars = 12000, warn_ratio = 0.85 },
      history   = { ceiling_chars = 0,     warn_ratio = 1.00 },
    },
    exempt = { "LEARNINGS.md" },
  },

  -- Tier membership. A minimal instance is valid; tiers only describe growth.
  tiers = {
    minimal  = { "AGENTS.md", "IDENTITY.md", "SOUL.md", "STATE.md", "TODO.md", "WARNING.md" },
    standard = { "USER.md", "MEMORY.md", "LEARNINGS.md", "library/INDEX.md" },
    optional = { "HEARTBEAT.md", "MISSIONS.md" },
  },

  -- Required nodes. Every workspace must contain these paths.
  nodes = {
    ["AGENTS.md"] = {
      class = "state", cluster = "control", owner = "athena", load = "boot_root", required = true,
      role = "workspace_index_and_protection_rules",
      routes = { identity = "IDENTITY.md", state = "STATE.md", graph = "schema/SCHEMA.lua" },
      requires = { "IDENTITY.md", "STATE.md" },
    },
    ["IDENTITY.md"] = {
      class = "state", cluster = "identity", owner = "shared", load = "orientation", required = true,
      role = "self_model", protected = true,
    },
    ["SOUL.md"] = {
      class = "state", cluster = "identity", owner = "shared", load = "orientation", required = true,
      role = "values_voice_antipatterns", protected = true,
    },
    ["USER.md"] = {
      class = "state", cluster = "identity", owner = "shared", load = "orientation", required = true,
      role = "operator_preferences_with_strippable_instance_faq", protected = true,
    },
    ["WARNING.md"] = {
      class = "state", cluster = "safety", owner = "human_priority", load = "orientation", required = true,
      role = "hard_limits_and_preaction_checklist", protected = true,
    },
    ["STATE.md"] = {
      class = "state", cluster = "active", owner = "athena", load = "current", required = true,
      role = "current_verified_operational_truth",
      write_when = { "reality_changed" },
    },
    ["TODO.md"] = {
      class = "state", cluster = "active", owner = "athena", load = "current", required = true,
      role = "active_task_queue",
      write_when = { "task_added_changed_completed" },
    },
    ["MEMORY.md"] = {
      class = "state", cluster = "memory", owner = "shared", load = "policy_on_demand", required = false,
      role = "memory_policy_pointer",
    },
    ["LEARNINGS.md"] = {
      class = "state", cluster = "knowledge", owner = "shared", load = "learning_on_demand", required = false,
      role = "durable_lessons_from_real_work",
    },
    ["schema/SCHEMA.lua"] = {
      class = "state", cluster = "control", owner = "athena", load = "structural_on_demand", required = false,
      role = "canonical_machine_readable_graph",
      read_when = { "routing_audit", "schema_validation" },
    },
    ["BINDING.schema.json"] = {
      class = "state", cluster = "control", owner = "athena", load = "structural_on_demand", required = false,
      role = "machine_checkable_binding_contract",
    },
    ["BOOTSTRAP.md"] = {
      class = "state", cluster = "control", owner = "athena", load = "first_boot_only", required = false,
      role = "stage1_identity_discovery", self_deleting = true,
    },
    ["BOOTSTRAP-EXTENDED.md"] = {
      class = "state", cluster = "control", owner = "athena", load = "first_boot_optional", required = false,
      role = "stage2_operational_contract", self_deleting = true,
    },
    ["INIT.md"] = {
      class = "state", cluster = "control", owner = "athena", load = "assimilation_only", required = false,
      role = "existing_agent_reconstitution_protocol", self_deleting = true,
    },
  },

  patterns = {
    ["library/<card>.md"]   = { class = "library", role = "manual_procedure" },
    ["knowledge/"]          = { class = "library", role = "curated_reference" },
    ["completed/"]          = { class = "history", role = "task_completion_records" },
    ["snapshots/"]          = { class = "history", role = "recovery_checkpoints" },
    ["journal/"]            = { class = "history", role = "narrative_event_log" },
    ["tools/<tool>"]        = { class = "library", role = "executable_capability" },
    ["templates/<x>.md"]    = { class = "library", role = "reusable_shape" },
  },

  invariants = {
    "load_smallest_sufficient_state_chain",
    "resolve_scope_before_action",
    "state_truth_outranks_memory_summary",
    "route_writes_to_narrowest_semantic_owner",
    "one_current_owner_per_claim",
    "history_is_evidence_not_instruction",
    "child_scope_may_not_weaken_parent_invariants",
    "runtime_difference_is_not_identity_change",
    "attempted_action_is_not_completed_action",
    "schema_and_human_state_must_not_drift",
    "memory_writes_require_operator_consent",
    "protected_files_require_consent",
    "bootstrap_files_delete_themselves_when_complete",
  },
}
